---
name: cc-skill-continuous-learning
description: "Self-Learning Harness Retro protocol: converts any user-caught bug, formatting mistake, or workflow failure into a persistent rule in LESSONS_LEARNED.md and a deterministic check in d:/skill/harness/ so the same mistake cannot recur."
risk: none
source: "Self-Learning Harness (Upgraded from everything-claude-code)"
date_added: "2026-12-01"
---

# Self-Learning Harness & Continuous Anti-Recurrence Protocol

Never rely on soft prose alone to prevent repeated mistakes. Every time the user flags a mistake, rework loop, or recurring error, turn that failure into **two durable defenses**:

1. **Feedforward Memory (`LESSONS_LEARNED.md`)** — automatically injected into every future session by `C:\Users\test123\.gemini\config\hooks.json` (`SessionStart` → `D:\skill\harness\session_start.py`).
2. **Deterministic Sensor / Guard (`D:\skill\harness\`)** — code-level check (linter, XML/AST verifier, or `PreToolUse` hook) that fails with non-zero exit code if the bug ever tries to return.

## Mandatory 4-Step Retro Loop (After Fixing Any User-Caught Mistake)

1. **Verify the root cause first** (Core Law 1) and confirm the fix passes real verification evidence (Core Law 2).
2. **Record the lesson in one command:**
   ```powershell
   python "D:\skill\harness\record_lesson.py" `
     --title "<Short imperative rule>" `
     --incident "<Exact symptom & session/file>" `
     --rule "<Concrete prevention rule>" `
     --gate "<Deterministic check command or hook>"
   ```
3. **Update the domain skill** inside `C:\Users\test123\.gemini\config\skills\net-*\modules\<skill>\SKILL.md` (never edit stale copies under `D:\skill\`).
4. **Upgrade the deterministic harness sensor** if the mistake is mechanically detectable (e.g., add a rule to `D:\skill\harness\check_docx_huit.py`, `pre_tool_guard.py`, or a project linter/unit test) and run `python D:\skill\harness\test_harness.py` to confirm 100% pass.

## Quick Commands

- List all active lessons & check bloat: `python D:\skill\harness\record_lesson.py --list`
- Record a new scoped lesson: `python D:\skill\harness\record_lesson.py --scope <global|docx|dotnet|web|python> --title "..." --incident "..." --rule "..." --gate "..."`
- Compact graduated lessons into cold archive (`LESSONS_ARCHIVE.md`): `python D:\skill\harness\compact_lessons.py`
- Run Word/HUIT quality gate before delivery: `python D:\skill\harness\check_docx_huit.py "<file.docx>"`
- Run full Harness self-test suite: `python -W error D:\skill\harness\test_harness.py`
