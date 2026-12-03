#!/usr/bin/env python3
"""
Deterministic Harness Sensor for Academic Word (.docx) & HUIT Reports
Enforces lessons L-001, L-002, L-003, and HUIT formatting standards mechanically.
Exit 0 = ALL CRITICAL GATES PASS | Exit 1 = CRITICAL FAILURE (do not deliver!)
"""
import argparse
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
W = f"{{{W_NS}}}"
R = f"{{{R_NS}}}"

# Local-path leak regexes (L-003)
LOCAL_PATH_PATTERNS = [
    re.compile(r"(?:^|[\s(\['\"])([A-Za-z]:\\[^\s<>\"']+)"),
    re.compile(r"(?:^|[\s(\['\"])([A-Za-z]:/(?:Users|skill|Desktop|Temp|Documents)[^\s<>\"']*)", re.I),
    re.compile(r"file:///", re.I),
    re.compile(r"https?://(?:localhost|127\.0\.0\.1)(?::\d+)?", re.I),
]

FAKE_DOT_LEADER_RE = re.compile(r"(?:\.\s+){5,}|\.{8,}")
LONG_UNBREAKABLE_RE = re.compile(r"(https?://\S{25,}|\S{45,})")


def para_text(p) -> str:
    return "".join(t.text or "" for t in p.iter(f"{W}t"))


def inspect_docx(docx_path: str, strict_huit: bool = True) -> dict:
    if not os.path.isfile(docx_path):
        return {"ok": False, "critical": [f"FILE_NOT_FOUND: {docx_path}"], "warnings": [], "stats": {}}

    critical = []
    warnings = []

    with zipfile.ZipFile(docx_path, "r") as zf:
        names = set(zf.namelist())
        if "word/document.xml" not in names:
            return {"ok": False, "critical": ["INVALID_DOCX: missing word/document.xml"], "warnings": [], "stats": {}}
        doc_xml = zf.read("word/document.xml")
        settings_xml = zf.read("word/settings.xml") if "word/settings.xml" in names else b""
        rels_xml = zf.read("word/_rels/document.xml.rels") if "word/_rels/document.xml.rels" in names else b""

    root = ET.fromstring(doc_xml)
    body = root.find(f"{W}body")
    paragraphs = list(root.iter(f"{W}p"))

    # Collect field instructions (instrText and fldSimple)
    instr_texts = [el.text or "" for el in root.iter(f"{W}instrText")]
    fld_simples = [el.attrib.get(f"{W}instr", "") for el in root.iter(f"{W}fldSimple")]
    all_fields = instr_texts + fld_simples
    field_blob = "\n".join(all_fields)

    has_toc_field = bool(re.search(r"\bTOC\b", field_blob, re.I))
    pageref_fields = re.findall(r"PAGEREF\s+\S+[^\n]*", field_blob, re.I)
    hyperlink_anchors = [el.attrib.get(f"{W}anchor", "") for el in root.iter(f"{W}hyperlink") if el.attrib.get(f"{W}anchor")]
    bookmarks = [el.attrib.get(f"{W}name", "") for el in root.iter(f"{W}bookmarkStart") if el.attrib.get(f"{W}name")]

    # External hyperlinks in rels
    ext_urls = []
    if rels_xml:
        rroot = ET.fromstring(rels_xml)
        for rel in rroot:
            tgt = rel.attrib.get("Target", "")
            if rel.attrib.get("TargetMode") == "External" or tgt.startswith(("http://", "https://", "file:")):
                ext_urls.append(tgt)

    # Track sections and paragraph checks
    justify_softbreak_hits = []
    justify_longtoken_hits = []
    fake_dot_leader_hits = []
    local_path_hits = []
    in_references = False
    in_toc_area = False
    toc_heading_seen = False

    # Build a set of paragraphs inside table cells (don't flag normal table code snippets as justify stretch unless justified)
    table_paras = set()
    for tbl in root.iter(f"{W}tbl"):
        for tp in tbl.iter(f"{W}p"):
            table_paras.add(tp)

    for idx, p in enumerate(paragraphs, 1):
        txt = para_text(p).strip()
        low = txt.lower()

        if re.match(r"^(tài liệu tham khảo|references)\b", low):
            in_references = True
            in_toc_area = False
        elif re.match(r"^(mục lục|danh mục hình|danh mục bảng)\b", low):
            in_toc_area = True
            toc_heading_seen = True
        elif (
            re.match(r"^(chương\s+1|mở đầu|phần\s+1)\b", low)
            and not FAKE_DOT_LEADER_RE.search(txt)
            and not re.search(r"\t\d+$", txt)
        ):
            in_toc_area = False

        ppr = p.find(f"{W}pPr")
        jc_val = None
        if ppr is not None:
            jc = ppr.find(f"{W}jc")
            if jc is not None:
                jc_val = jc.attrib.get(f"{W}val")

        # [L-001] Justify stretch checks
        if jc_val == "both" and txt:
            soft_breaks = [
                br for br in p.iter(f"{W}br")
                if br.attrib.get(f"{W}type", "textWrapping") not in ("page", "column")
            ]
            if soft_breaks:
                justify_softbreak_hits.append((idx, txt[:80]))
            if LONG_UNBREAKABLE_RE.search(txt) and len(txt) < 260:
                justify_longtoken_hits.append((idx, txt[:80]))

        # [L-002] Fake manual dot leaders in TOC/LOF/LOT without field/hyperlink
        if in_toc_area and FAKE_DOT_LEADER_RE.search(txt):
            has_fld_in_p = any(True for _ in p.iter(f"{W}instrText")) or any(True for _ in p.iter(f"{W}fldSimple"))
            has_hl_in_p = any(el.attrib.get(f"{W}anchor") for el in p.iter(f"{W}hyperlink"))
            if not (has_fld_in_p or has_hl_in_p):
                fake_dot_leader_hits.append((idx, txt[:80]))

        # [L-003] Local file path leak in References (critical) or external hyperlinks
        if in_references and txt:
            for pat in LOCAL_PATH_PATTERNS:
                m = pat.search(txt)
                if m:
                    local_path_hits.append((idx, m.group(0)[:80]))
                    break

    for u in ext_urls:
        if u.lower().startswith("file:") or re.match(r"^[A-Za-z]:[/\\]", u) or "localhost" in u.lower() or "127.0.0.1" in u:
            local_path_hits.append(("REL_HYPERLINK", u[:90]))

    # Evaluate L-001
    if justify_softbreak_hits:
        sample = "; ".join(f"P{i}: '{s}'" for i, s in justify_softbreak_hits[:3])
        critical.append(
            f"[L-001 JUSTIFY_STRETCH] Phát hiện {len(justify_softbreak_hits)} đoạn căn đều (Justify) chứa ngắt dòng mềm <w:br/> gây kéo giãn chữ ({sample})"
        )
    if justify_longtoken_hits:
        sample = "; ".join(f"P{i}: '{s}'" for i, s in justify_longtoken_hits[:3])
        warnings.append(
            f"[L-001 JUSTIFY_LONG_URL] {len(justify_longtoken_hits)} đoạn Justify chứa URL/chuỗi dài dễ kéo giãn khoảng trắng — nên đổi sang căn trái ({sample})"
        )

    # Evaluate L-002
    if toc_heading_seen:
        clickable_toc = has_toc_field or (len(hyperlink_anchors) >= 3) or any("\\h" in f for f in pageref_fields)
        if not clickable_toc:
            critical.append(
                "[L-002 TOC_HYPERLINK] Có mục lục/danh mục nhưng KHÔNG tìm thấy Word Field (TOC / PAGEREF \\h) hoặc internal hyperlink anchor để bấm Ctrl+Click nhảy trang."
            )
    if fake_dot_leader_hits:
        sample = "; ".join(f"P{i}: '{s}'" for i, s in fake_dot_leader_hits[:3])
        critical.append(
            f"[L-002 FAKE_DOT_LEADER] Phát hiện {len(fake_dot_leader_hits)} dòng mục lục gõ dấu chấm thủ công không có trường tự động ({sample})"
        )

    # Evaluate L-003
    if local_path_hits:
        sample = "; ".join(f"{i}: '{s}'" for i, s in local_path_hits[:4])
        critical.append(
            f"[L-003 LOCAL_REF_LEAK] Phát hiện {len(local_path_hits)} đường dẫn cục bộ trên máy lọt vào Tài liệu tham khảo/Hyperlink ({sample})"
        )

    # Evaluate HUIT page geometry & margins (strict_huit)
    if strict_huit:
        sect_prs = list(root.iter(f"{W}sectPr"))
        bad_margins = []
        bad_pagesize = []
        for s_idx, sp in enumerate(sect_prs, 1):
            pgSz = sp.find(f"{W}pgSz")
            if pgSz is not None:
                w = int(pgSz.attrib.get(f"{W}w", 0))
                h = int(pgSz.attrib.get(f"{W}h", 0))
                # A4 = 11906 x 16838 twips (allow landscape or +-300 tolerance)
                is_a4 = (abs(w - 11906) <= 300 and abs(h - 16838) <= 300) or (abs(h - 11906) <= 300 and abs(w - 16838) <= 300)
                if not is_a4:
                    bad_pagesize.append(f"Section {s_idx}: {w}x{h} twips (không phải A4)")
            pgMar = sp.find(f"{W}pgMar")
            if pgMar is not None:
                left = int(pgMar.attrib.get(f"{W}left", 0))
                right = int(pgMar.attrib.get(f"{W}right", 0))
                top = int(pgMar.attrib.get(f"{W}top", 0))
                bottom = int(pgMar.attrib.get(f"{W}bottom", 0))
                # HUIT: left=3.0cm (~1701 twips), right/top/bottom=2.0cm (~1134 twips), allow +-150 twips
                if not (abs(left - 1701) <= 180 and abs(right - 1134) <= 180 and abs(top - 1134) <= 180 and abs(bottom - 1134) <= 180):
                    bad_margins.append(f"Section {s_idx}: L={left/567:.2f} R={right/567:.2f} T={top/567:.2f} B={bottom/567:.2f} cm")
        if bad_pagesize:
            critical.append("[HUIT_PAGE_SIZE] Sai khổ giấy A4: " + ", ".join(bad_pagesize))
        if bad_margins:
            warnings.append("[HUIT_MARGINS] Lề khác chuẩn 3-2-2-2 cm: " + ", ".join(bad_margins))

        # Check spelling/grammar squiggle suppression
        if settings_xml:
            s_txt = settings_xml.decode("utf-8", errors="ignore")
            if "hideSpellingErrors" not in s_txt and "noProof" not in doc_xml.decode("utf-8", errors="ignore"):
                warnings.append("[HUIT_PROOFING] Chưa bật hideSpellingErrors/noProof (có thể hiện gạch sóng đỏ/xanh trong Word).")

    stats = {
        "paragraphs": len(paragraphs),
        "toc_field": has_toc_field,
        "pageref_fields": len(pageref_fields),
        "internal_anchor_hyperlinks": len(hyperlink_anchors),
        "bookmarks": len(bookmarks),
        "external_urls": len(ext_urls),
    }
    return {"ok": len(critical) == 0, "critical": critical, "warnings": warnings, "stats": stats}


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic Harness Quality Gate for Word/HUIT .docx reports")
    parser.add_argument("docx", help="Path to .docx file")
    parser.add_argument("--no-huit-geometry", action="store_true", help="Skip HUIT A4/margin checks")
    args = parser.parse_args()

    res = inspect_docx(args.docx, strict_huit=not args.no_huit_geometry)
    status = "PASS" if res["ok"] else "FAIL"
    print(f"=== HARNESS DOCX GATE [{status}]: {args.docx} ===")
    print("Stats:", res["stats"])
    if res["critical"]:
        print(f"\nCRITICAL FAILURES ({len(res['critical'])}):")
        for c in res["critical"]:
            print("  [X]", c)
    if res["warnings"]:
        print(f"\nWARNINGS ({len(res['warnings'])}):")
        for w in res["warnings"]:
            print("  [!]", w)
    if res["ok"]:
        print("\nALL CRITICAL GATES PASSED (EXIT 0).")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
