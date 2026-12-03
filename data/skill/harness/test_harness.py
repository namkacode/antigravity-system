#!/usr/bin/env python3
"""Portable end-to-end automated verification suite for the Self-Learning Harness (10 gates)."""
import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
import zipfile

HARNESS_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(HARNESS_DIR)
GEMINI_HOME = os.path.join(os.path.expanduser("~"), ".gemini")

HOOKS_JSON = os.path.join(GEMINI_HOME, "config", "hooks.json")
GEMINI_MD = os.path.join(GEMINI_HOME, "GEMINI.md")
GEMINI_BACKUP = os.path.join(SKILL_ROOT, "knowledge-vault", "GEMINI_CONSTITUTION_BACKUP.md")
LESSONS_MD = os.path.join(SKILL_ROOT, "knowledge-vault", "LESSONS_LEARNED.md")
CHECK_DOCX = os.path.join(HARNESS_DIR, "check_docx_huit.py")
RECORD_LESSON = os.path.join(HARNESS_DIR, "record_lesson.py")
COMPACT_LESSONS = os.path.join(HARNESS_DIR, "compact_lessons.py")
THESIS_CANONICAL = os.path.join(GEMINI_HOME, "config", "skills", "net-business-seo", "modules", "vietnam-student-thesis", "SKILL.md")
THESIS_LEGACY = os.path.join(SKILL_ROOT, "vietnam-student-thesis", "SKILL.md")


def build_minimal_docx(path: str, doc_xml: str, settings_xml: str = "", rels_xml: str = ""):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("word/document.xml", doc_xml.encode("utf-8"))
        if settings_xml:
            zf.writestr("word/settings.xml", settings_xml.encode("utf-8"))
        if rels_xml:
            zf.writestr("word/_rels/document.xml.rels", rels_xml.encode("utf-8"))


class TestSelfLearningHarness(unittest.TestCase):
    def test_01_hooks_json_valid_schema(self):
        self.assertTrue(os.path.isfile(HOOKS_JSON), f"hooks.json missing at {HOOKS_JSON}")
        with open(HOOKS_JSON, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertIn("self-learning-session-start", data)
        self.assertIn("anti-split-brain-skill-guard", data)
        self.assertTrue(data["self-learning-session-start"]["enabled"])
        self.assertTrue(data["anti-split-brain-skill-guard"]["enabled"])
        self.assertEqual(data["anti-split-brain-skill-guard"]["PreToolUse"][0]["matcher"], "read_file|view_file")

    def test_02_session_start_hook_contract_and_speed(self):
        with open(HOOKS_JSON, encoding="utf-8") as fh:
            cmd_str = json.load(fh)["self-learning-session-start"]["SessionStart"][0]["command"]
        payload = json.dumps({
            "conversationId": "test-conv",
            "workspacePaths": [SKILL_ROOT],
            "hookEventName": "SessionStart",
            "modelName": "auto",
        })
        t0 = time.perf_counter()
        res = subprocess.run(cmd_str, shell=True, input=payload, capture_output=True, text=True, encoding="utf-8", timeout=5)
        elapsed_ms = (time.perf_counter() - t0) * 1000
        self.assertEqual(res.returncode, 0, res.stderr)
        out = json.loads(res.stdout)
        msg = out["injectSteps"][0]["systemMessage"]["systemMessage"]
        for lid in ["[L-001]", "[L-005]", "[L-007]", "[L-008]"]:
            self.assertIn(lid, msg)
        self.assertLessEqual(len(msg), 3200)
        self.assertLess(elapsed_ms, 3000)

    def test_03_session_start_context_aware_scope_filtering(self):
        with open(HOOKS_JSON, encoding="utf-8") as fh:
            cmd_str = json.load(fh)["self-learning-session-start"]["SessionStart"][0]["command"]
        with tempfile.TemporaryDirectory() as td_dotnet, tempfile.TemporaryDirectory() as td_docx:
            with open(os.path.join(td_dotnet, "ShopApi.csproj"), "w", encoding="utf-8") as fh:
                fh.write("<Project />")
            res_net = subprocess.run(
                cmd_str,
                shell=True,
                input=json.dumps({"workspacePaths": [td_dotnet], "hookEventName": "SessionStart"}),
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=5,
            )
            msg_net = json.loads(res_net.stdout)["injectSteps"][0]["systemMessage"]["systemMessage"]
            self.assertIn("dotnet", msg_net)
            self.assertIn("[L-007]", msg_net)
            self.assertNotIn("[L-001]", msg_net)

            with open(os.path.join(td_docx, "BaoCao.docx"), "wb") as fh:
                fh.write(b"PK")
            res_doc = subprocess.run(
                cmd_str,
                shell=True,
                input=json.dumps({"workspacePaths": [td_docx], "hookEventName": "SessionStart"}),
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=5,
            )
            msg_doc = json.loads(res_doc.stdout)["injectSteps"][0]["systemMessage"]["systemMessage"]
            self.assertIn("docx", msg_doc)
            self.assertIn("[L-001]", msg_doc)
            self.assertIn("[L-008]", msg_doc)

    def test_04_pre_tool_guard_blocks_stale_skills_and_allows_canonical(self):
        with open(HOOKS_JSON, encoding="utf-8") as fh:
            cmd_str = json.load(fh)["anti-split-brain-skill-guard"]["PreToolUse"][0]["hooks"][0]["command"]
        cases = [
            (os.path.join(SKILL_ROOT, "vietnam-student-thesis", "SKILL.md"), "deny"),
            (os.path.join(SKILL_ROOT, "lucian-uxui", "SKILL.md").replace("\\", "/"), "deny"),
            (os.path.join(SKILL_ROOT, "antigravity-awesome-skills-main", "skills", "foo", "SKILL.md"), "deny"),
            (THESIS_CANONICAL, "allow"),
            (os.path.join(SKILL_ROOT, "debugger", "scripts", "unlock-build.ps1"), "allow"),
            (LESSONS_MD, "allow"),
        ]
        for path, expected in cases:
            payload = json.dumps({
                "hookEventName": "PreToolUse",
                "toolCall": {"id": "t1", "name": "read_file", "args": {"Path": path}},
            })
            res = subprocess.run(cmd_str, shell=True, input=payload, capture_output=True, text=True, encoding="utf-8", timeout=5)
            self.assertEqual(res.returncode, 0, res.stderr)
            out = json.loads(res.stdout)
            self.assertEqual(out.get("decision"), expected, f"Failed for {path}: {out}")
            if expected == "deny":
                self.assertIn("net-", out.get("reason", ""))

    def test_05_docx_sensor_catches_all_recurring_bugs(self):
        broken_xml = """<?xml version="1.0" encoding="UTF-8"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p><w:r><w:t>MỤC LỤC</w:t></w:r></w:p>
    <w:p><w:r><w:t>Chương 1 . . . . . . . . . . . . 1</w:t></w:r></w:p>
    <w:p><w:r><w:t>CHƯƠNG 1: TỔNG QUAN</w:t></w:r></w:p>
    <w:p>
      <w:pPr><w:jc w:val="both"/></w:pPr>
      <w:r><w:t>Dòng có ngắt mềm bị kéo giãn chữ</w:t><w:br/><w:t>Dòng hai</w:t></w:r>
    </w:p>
    <w:p><w:r><w:t>TÀI LIỆU THAM KHẢO</w:t></w:r></w:p>
    <w:p><w:r><w:t>[1] Báo cáo nội bộ tại C:\\Users\\sample\\Desktop\\tailieu.pdf</w:t></w:r></w:p>
    <w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr>
  </w:body>
</w:document>"""
        with tempfile.TemporaryDirectory() as td:
            fp = os.path.join(td, "broken.docx")
            build_minimal_docx(fp, broken_xml)
            res = subprocess.run(["python", CHECK_DOCX, fp], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(res.returncode, 1, res.stdout)
            for code in ["L-001 JUSTIFY_STRETCH", "L-002 TOC_HYPERLINK", "L-002 FAKE_DOT_LEADER", "L-003 LOCAL_REF_LEAK", "HUIT_PAGE_SIZE"]:
                self.assertIn(code, res.stdout)

    def test_06_docx_sensor_passes_clean_huit_doc(self):
        clean_xml = """<?xml version="1.0" encoding="UTF-8"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p><w:r><w:t>MỤC LỤC</w:t></w:r></w:p>
    <w:p>
      <w:hyperlink w:anchor="_Toc1">
        <w:r><w:t>CHƯƠNG 1: TỔNG QUAN</w:t></w:r>
        <w:r><w:instrText xml:space="preserve"> PAGEREF _Toc1 \\h </w:instrText></w:r>
      </w:hyperlink>
    </w:p>
    <w:p>
      <w:bookmarkStart w:id="0" w:name="_Toc1"/>
      <w:r><w:t>CHƯƠNG 1: TỔNG QUAN</w:t></w:r>
      <w:bookmarkEnd w:id="0"/>
    </w:p>
    <w:p>
      <w:pPr><w:jc w:val="both"/></w:pPr>
      <w:r><w:t>Đoạn văn chuẩn HUIT căn đều không dùng ngắt dòng mềm.</w:t></w:r>
    </w:p>
    <w:p><w:r><w:t>TÀI LIỆU THAM KHẢO</w:t></w:r></w:p>
    <w:p><w:r><w:t>[1] Python Documentation, https://docs.python.org/3/</w:t></w:r></w:p>
    <w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1701"/></w:sectPr>
  </w:body>
</w:document>"""
        settings_xml = """<?xml version="1.0" encoding="UTF-8"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:hideSpellingErrors/><w:hideGrammarErrors/>
</w:settings>"""
        with tempfile.TemporaryDirectory() as td:
            fp = os.path.join(td, "clean_huit.docx")
            build_minimal_docx(fp, clean_xml, settings_xml=settings_xml)
            res = subprocess.run(["python", CHECK_DOCX, fp], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(res.returncode, 0, res.stdout)
            self.assertIn("ALL CRITICAL GATES PASSED", res.stdout)

    def test_07_record_lesson_lists_all_8_lessons(self):
        res = subprocess.run(["python", RECORD_LESSON, "--list"], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("[L-007]", res.stdout)
        self.assertIn("[L-008]", res.stdout)

    def test_08_compact_lessons_moves_graduated_to_cold_archive(self):
        with tempfile.TemporaryDirectory() as td:
            tmp_ledger = os.path.join(td, "LESSONS_LEARNED.md")
            tmp_arch = os.path.join(td, "LESSONS_ARCHIVE.md")
            shutil.copy2(LESSONS_MD, tmp_ledger)
            res = subprocess.run(
                ["python", COMPACT_LESSONS, "--ledger", tmp_ledger, "--archive", tmp_arch],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("archived=4", res.stdout)
            with open(tmp_ledger, encoding="utf-8") as fh:
                compacted = fh.read()
            with open(tmp_arch, encoding="utf-8") as fh:
                archived = fh.read()
            self.assertLess(len(compacted.encode("utf-8")), os.path.getsize(LESSONS_MD))
            self.assertIn("[L-001]", archived)
            self.assertIn("[L-005]", archived)
            self.assertIn("[L-007]", compacted)

    def test_09_zero_personal_identity_in_thesis_skills(self):
        self.assertFalse(os.path.exists(THESIS_LEGACY), "Stale legacy vietnam-student-thesis/SKILL.md should stay removed")
        with open(THESIS_CANONICAL, encoding="utf-8") as fh:
            txt = fh.read()
        self.assertNotRegex(txt, r"\b20\d{8}\b", f"Concrete 10-digit student ID leaked in {THESIS_CANONICAL}")
        self.assertNotRegex(txt, r"\b\d{2}DH[A-Z]{2}\d{2}\b", f"Concrete class code leaked in {THESIS_CANONICAL}")
        self.assertIn("[MSSV]", txt, f"Expected anonymous placeholder [MSSV] in {THESIS_CANONICAL}")

    def test_10_gemini_constitution_restored_rules_and_backup_sync(self):
        with open(GEMINI_MD, encoding="utf-8") as fh:
            g_txt = fh.read()
        with open(GEMINI_BACKUP, encoding="utf-8") as fh:
            b_txt = fh.read()
        self.assertEqual(g_txt, b_txt, "GEMINI.md backup out of sync")
        self.assertLess(len(g_txt.encode("utf-8")), 14000, "GEMINI.md too large")
        for kw in ["Human-in-the-loop", "nhược điểm/đánh đổi", "Bảo mật danh tính Freelance", "CORE LAW 11"]:
            self.assertIn(kw, g_txt)


if __name__ == "__main__":
    unittest.main(verbosity=2)
