#!/usr/bin/env python3
"""
Portable Self-Learning Harness Compactor:
Moves full prose of `@status: GRADUATED` lessons from LESSONS_LEARNED.md into cold
archive LESSONS_ARCHIVE.md while keeping compact 1-line code-gate pointers in the hot ledger.
"""
import argparse
import datetime
import os
import re
import sys

HARNESS_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(HARNESS_DIR)
DEFAULT_LEDGER = os.path.join(SKILL_ROOT, "knowledge-vault", "LESSONS_LEARNED.md")
DEFAULT_ARCHIVE = os.path.join(SKILL_ROOT, "knowledge-vault", "LESSONS_ARCHIVE.md")


def compact(ledger_path: str = DEFAULT_LEDGER, archive_path: str = DEFAULT_ARCHIVE, dry_run: bool = False) -> dict:
    if not os.path.isfile(ledger_path):
        raise FileNotFoundError(ledger_path)

    with open(ledger_path, "r", encoding="utf-8") as fh:
        raw = fh.read()
    before_bytes = len(raw.encode("utf-8"))

    lines = raw.splitlines()
    out_lines = []
    archived_blocks = []

    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("### [L-"):
            block = [ln]
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(("### [L-", "## ", "---")):
                block.append(lines[i])
                i += 1
            btxt = "\n".join(block).strip()
            is_grad = bool(re.search(r"^- \*\*@status:\*\*\s*`?GRADUATED`?", btxt, re.M))
            has_incident = bool(re.search(r"^- \*\*Sự cố cũ", btxt, re.M))
            if is_grad and has_incident:
                title_ln = block[0].strip()
                sc = re.search(r"^- \*\*@scope:\*\*\s*`?(\w+)`?", btxt, re.M)
                gt = re.search(r"^- \*\*Cảm biến chặn cơ học:\*\*\s*(.+)$", btxt, re.M)
                rl = re.search(r"^- \*\*Luật cấm tái phạm:\*\*\s*(.+)$", btxt, re.M)
                scope_val = sc.group(1) if sc else "global"
                gate_val = gt.group(1).strip() if gt else (rl.group(1).strip() if rl else "")
                out_lines.append(title_ln)
                out_lines.append(f"- **@scope:** `{scope_val}`")
                out_lines.append("- **@status:** `GRADUATED`")
                out_lines.append(f"- **Cảm biến chặn cơ học:** {gate_val}")
                out_lines.append("")
                archived_blocks.append(btxt)
            else:
                out_lines.extend(block)
        else:
            out_lines.append(ln)
            i += 1

    new_ledger = "\n".join(out_lines).rstrip() + "\n"
    after_bytes = len(new_ledger.encode("utf-8"))

    if archived_blocks and not dry_run:
        with open(ledger_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(new_ledger)
        stamp = datetime.date.today().isoformat()
        arch_exists = os.path.isfile(archive_path)
        with open(archive_path, "a", encoding="utf-8", newline="\n") as afh:
            if not arch_exists:
                afh.write("# KHO LƯU TRỮ LẠNH CÁC BÀI HỌC ĐÃ HÓA CODE (LESSONS ARCHIVE)\n")
            afh.write(f"\n## Đợt nén lưu trữ lạnh ({stamp})\n\n")
            afh.write("\n\n".join(archived_blocks) + "\n")

    return {
        "archived_count": len(archived_blocks),
        "before_bytes": before_bytes,
        "after_bytes": after_bytes,
        "saved_bytes": before_bytes - after_bytes,
        "dry_run": dry_run,
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Compact GRADUATED lessons into LESSONS_ARCHIVE.md")
    p.add_argument("--ledger", default=DEFAULT_LEDGER)
    p.add_argument("--archive", default=DEFAULT_ARCHIVE)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    res = compact(args.ledger, args.archive, dry_run=args.dry_run)
    print(
        f"Compaction {'(DRY RUN) ' if res['dry_run'] else ''}complete: "
        f"archived={res['archived_count']} | {res['before_bytes']} B -> {res['after_bytes']} B "
        f"(saved {res['saved_bytes']} B)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
