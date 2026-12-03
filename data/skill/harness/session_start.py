#!/usr/bin/env python3
"""
Antigravity SessionStart Harness Hook (Portable + Context-Aware + Anti-Bloat)
- Resolves SKILL_ROOT relative to __file__ and GEMINI_HOME via expanduser("~").
- Detects active project stack from stdin `workspacePaths` / `cwd`.
- Injects ONLY `global` + matching project-scope lessons.
- Renders `GRADUATED` (code-enforced) lessons as compact 1-line gate pointers.
"""
import json
import os
import sys

HARNESS_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(HARNESS_DIR)
GEMINI_SKILLS = os.path.join(os.path.expanduser("~"), ".gemini", "config", "skills")
LESSONS_PATH = os.path.join(SKILL_ROOT, "knowledge-vault", "LESSONS_LEARNED.md")
RECORD_CMD = os.path.join(HARNESS_DIR, "record_lesson.py")
MAX_CHARS = 3200
VALID_SCOPES = {"global", "docx", "dotnet", "web", "python"}


def detect_scopes(payload: dict) -> set:
    scopes = {"global"}
    paths = list(payload.get("workspacePaths") or [])
    cwd = payload.get("cwd")
    if cwd:
        paths.append(cwd)

    last_input = (payload.get("lastUserInput") or "").lower()
    if any(k in last_input for k in ("docx", "word", "huit", "báo cáo", "đồ án", "khóa luận", "mục lục")):
        scopes.add("docx")

    norm_skill_root = os.path.normpath(SKILL_ROOT).lower()
    for base in paths:
        if not base or not os.path.isdir(base):
            continue
        norm_base = os.path.normpath(base).lower()
        if norm_base == norm_skill_root:
            scopes.update({"docx", "python"})
            continue

        try:
            entries = list(os.scandir(base))
            sub_entries = []
            for e in entries[:80]:
                if e.is_dir() and e.name.lower() not in (".git", "node_modules", "bin", "obj", ".venv", "__pycache__"):
                    try:
                        sub_entries.extend(list(os.scandir(e.path))[:40])
                    except OSError:
                        pass
            for e in entries + sub_entries:
                nm = e.name.lower()
                if nm.endswith((".csproj", ".sln")):
                    scopes.add("dotnet")
                elif nm in ("package.json", "next.config.ts", "next.config.mjs", "vite.config.ts") or nm.endswith((".tsx", ".vue")):
                    scopes.add("web")
                elif nm.endswith(".docx"):
                    scopes.add("docx")
                elif nm in ("pyproject.toml", "requirements.txt") or nm.endswith(".py"):
                    scopes.add("python")
        except OSError:
            pass

    return scopes


def parse_lessons(path: str) -> list:
    if not os.path.isfile(path):
        return []
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        lines = fh.read().splitlines()

    entries = []
    cur = None

    def flush():
        if cur:
            entries.append(cur)

    for ln in lines:
        s = ln.strip()
        if s.startswith("### [L-"):
            flush()
            cur = {"title": s[4:].strip(), "scope": "global", "status": "ACTIVE", "rule": "", "gate": ""}
        elif cur is not None:
            if s.startswith("- **@scope:**"):
                val = s.split(":**", 1)[1].strip().strip("`").lower()
                cur["scope"] = val if val in VALID_SCOPES else "global"
            elif s.startswith("- **@status:**"):
                cur["status"] = s.split(":**", 1)[1].strip().strip("`").upper()
            elif s.startswith("- **Luật cấm tái phạm:**"):
                cur["rule"] = s.split(":**", 1)[1].strip()
            elif s.startswith("- **Cảm biến chặn cơ học:**"):
                cur["gate"] = s.split(":**", 1)[1].strip()
    flush()
    return entries


def build_injection(payload: dict, lessons_path: str = LESSONS_PATH) -> str:
    entries = parse_lessons(lessons_path)
    if not entries:
        return ""

    active_scopes = detect_scopes(payload)
    matched = [e for e in entries if e["scope"] in active_scopes]
    if not matched:
        matched = [e for e in entries if e["scope"] == "global"]

    active_blocks = []
    grad_blocks = []
    for e in reversed(matched):
        if e["status"] == "GRADUATED" and e["gate"]:
            grad_blocks.append(f"- {e['title']} [CODE-GATE] -> {e['gate']}")
        else:
            line = f"- {e['title']} ({e['scope']}): {e['rule']}"
            if e["gate"]:
                line += f" | Gate: {e['gate']}"
            active_blocks.append(line)

    scope_label = ", ".join(sorted(active_scopes))
    header = (
        f"[SELF-LEARNING HARNESS ACTIVE | scopes: {scope_label}]\n"
        f"Nạp lọc {len(matched)}/{len(entries)} quy tắc khớp dự án từ `{lessons_path}`.\n"
        f"• Nguồn skill duy nhất: `{GEMINI_SKILLS}\\net-*\\modules\\` (bị chặn cơ học nếu đọc bản cũ ở `{SKILL_ROOT}`).\n"
        f"• Sau MỌI lần người dùng bắt lỗi mới: ghi bằng `python \"{RECORD_CMD}\"`.\n\n"
    )

    body_lines = []
    used = len(header) + 60
    for b in active_blocks + grad_blocks:
        if used + len(b) + 1 > MAX_CHARS:
            body_lines.append(f"... (lọc gọn trần {MAX_CHARS} ký tự; xem đủ tại `{lessons_path}`)")
            break
        body_lines.append(b)
        used += len(b) + 1

    return header + "\n".join(body_lines)


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        payload = {}

    msg = build_injection(payload)
    if not msg:
        sys.stdout.write("{}")
        return 0

    out = {"injectSteps": [{"systemMessage": {"systemMessage": msg}}]}
    sys.stdout.write(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.stdout.write("{}")
        sys.exit(0)
