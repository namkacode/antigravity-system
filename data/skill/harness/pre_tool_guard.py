#!/usr/bin/env python3
"""
Antigravity PreToolUse Harness Guard (Portable, matcher: read_file|view_file)
Mechanically blocks reading stale legacy duplicate SKILL.md files inside SKILL_ROOT
and redirects the agent to the single source of truth under ~/.gemini/config/skills/net-*/modules/.
"""
import json
import os
import sys

HARNESS_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(HARNESS_DIR)
CANON_SKILLS = os.path.join(os.path.expanduser("~"), ".gemini", "config", "skills")

STALE_SKILL_HUB = {
    "vietnam-student-thesis": "net-business-seo",
    "lucian-uxui": "net-web-frontend",
    "open-design": "net-web-frontend",
    "interactive-motion-ui": "net-web-frontend",
    "morph-ppt-generator": "net-business-seo",
    "video-shotcraft": "net-ai-ml",
    "promptfilm": "net-ai-ml",
    "plantuml-architect": "net-testing-qa",
    "systematic-debugging": "net-testing-qa",
    "verification-before-completion": "net-testing-qa",
    "tdd-workflow": "net-testing-qa",
    "testing-qa": "net-testing-qa",
    "debugger": "net-testing-qa",
    "security-audit": "net-security-re",
    "rea": "net-security-re",
}


def check_path(raw_path: str):
    if not raw_path:
        return None
    norm = os.path.normpath(raw_path).replace("/", "\\").lower()
    root_low = os.path.normpath(SKILL_ROOT).replace("/", "\\").lower()

    archive_prefix = root_low + "\\antigravity-awesome-skills-main\\"
    if norm.startswith(archive_prefix) and norm.endswith("skill.md"):
        return (
            "HARNESS GUARD [L-005 SPLIT-BRAIN]: Chặn đọc bản kho lưu trữ cũ. "
            f"Hãy đọc từ nguồn chân lý duy nhất: {CANON_SKILLS}\\net-*\\modules\\."
        )

    for legacy_name, net in STALE_SKILL_HUB.items():
        stale_skill_md = f"{root_low}\\{legacy_name}\\skill.md"
        if norm == stale_skill_md:
            canonical = os.path.join(CANON_SKILLS, net, "modules", legacy_name, "SKILL.md")
            return (
                f"HARNESS GUARD [L-005 SPLIT-BRAIN]: Chặn đọc bản skill CŨ tại '{raw_path}'. "
                f"Hãy đọc bản chuẩn mới nhất tại: {canonical}"
            )

    return None


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        sys.stdout.write(json.dumps({"decision": "allow"}))
        return 0

    tool_call = payload.get("toolCall") or {}
    tool_name = (tool_call.get("name") or "").lower()
    args = tool_call.get("args") or {}

    if tool_name in ("read_file", "view_file"):
        target = args.get("Path") or args.get("path") or args.get("AbsolutePath") or ""
        reason = check_path(str(target))
        if reason:
            sys.stdout.write(json.dumps({"decision": "deny", "reason": reason}, ensure_ascii=False))
            return 0

    sys.stdout.write(json.dumps({"decision": "allow"}))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.stdout.write(json.dumps({"decision": "allow"}))
        sys.exit(0)
