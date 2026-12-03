#!/usr/bin/env python3
"""
Portable CLI helper for the Self-Learning Harness:
- Resolves LESSONS_LEARNED.md relative to __file__ (works on C: or D: on any machine).
- Records verified anti-recurrence lessons with @scope and @status tags.
- Automatically emits [COMPACT_NEEDED] when active lessons > 15 or file > 6 KB.
"""
import argparse
import datetime
import os
import re
import sys

HARNESS_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(HARNESS_DIR)
LESSONS_PATH = os.path.join(SKILL_ROOT, "knowledge-vault", "LESSONS_LEARNED.md")
COMPACT_CMD = os.path.join(HARNESS_DIR, "compact_lessons.py")
ACTIVE_THRESHOLD = 15
BYTES_THRESHOLD = 6144
SCOPES = ("global", "docx", "dotnet", "web", "python")


def read_text(path: str) -> str:
    if not os.path.isfile(path):
        return ""
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def check_bloat(path: str) -> bool:
    txt = read_text(path)
    active_cnt = len(re.findall(r"^- \*\*@status:\*\*\s*`?ACTIVE`?", txt, re.M))
    total_cnt = len(re.findall(r"^### \[L-\d+\]", txt, re.M))
    size_b = os.path.getsize(path) if os.path.isfile(path) else 0
    if active_cnt > ACTIVE_THRESHOLD or size_b > BYTES_THRESHOLD:
        print(
            f"[COMPACT_NEEDED] LESSONS_LEARNED.md đạt {total_cnt} mục ({active_cnt} ACTIVE, {size_b} B). "
            f'Hãy chạy: python "{COMPACT_CMD}"'
        )
        return True
    return False


def list_lessons(path: str = LESSONS_PATH) -> int:
    txt = read_text(path)
    if not txt:
        print("LESSONS_LEARNED.md not found.")
        return 1
    blocks = re.split(r"(?=^### \[L-\d+\])", txt, flags=re.M)
    items = []
    for b in blocks:
        m = re.match(r"^### \[(L-\d+)\]\s*(.+)$", b, re.M)
        if not m:
            continue
        lid, title = m.group(1), m.group(2).strip()
        sc = re.search(r"^- \*\*@scope:\*\*\s*`?(\w+)`?", b, re.M)
        st = re.search(r"^- \*\*@status:\*\*\s*`?(\w+)`?", b, re.M)
        items.append((lid, sc.group(1) if sc else "global", st.group(1) if st else "ACTIVE", title))
    print(f"Active ledger ({path}): {len(items)} lessons ({os.path.getsize(path)} B)")
    for lid, sc, st, title in items:
        print(f"  [{lid}] ({sc:6s} | {st:9s}) {title}")
    check_bloat(path)
    return 0


def next_id(txt: str) -> str:
    nums = [int(n) for n in re.findall(r"### \[L-(\d+)\]", txt)]
    nxt = (max(nums) + 1) if nums else 1
    return f"L-{nxt:03d}"


def add_lesson(title: str, incident: str, rule: str, gate: str, scope: str, status: str, path: str = LESSONS_PATH) -> int:
    txt = read_text(path) or "# SỔ LỖI CẤM TÁI PHẠM\n"
    lid = next_id(txt)
    today = datetime.date.today().isoformat()
    block = (
        f"\n### [{lid}] {title.strip()} ({today})\n"
        f"- **@scope:** `{scope}`\n"
        f"- **@status:** `{status}`\n"
        f"- **Sự cố cũ:** {incident.strip()}\n"
        f"- **Luật cấm tái phạm:** {rule.strip()}\n"
    )
    if gate:
        block += f"- **Cảm biến chặn cơ học:** {gate.strip()}\n"
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(block)
    print(f"Recorded [{lid}] ({scope} | {status}) {title.strip()} -> {path}")
    check_bloat(path)
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Record or list anti-recurrence lessons in the Self-Learning Harness")
    p.add_argument("--list", action="store_true", help="List all lessons with scope & status")
    p.add_argument("--title", help="Short imperative title")
    p.add_argument("--incident", help="Exact past mistake")
    p.add_argument("--rule", help="Mandatory prevention rule")
    p.add_argument("--gate", default="", help="Deterministic check command or hook")
    p.add_argument("--scope", default="global", choices=SCOPES, help="Project scope tag")
    p.add_argument("--status", default="ACTIVE", choices=("ACTIVE", "GRADUATED"), help="ACTIVE or GRADUATED")
    p.add_argument("--path", default=LESSONS_PATH, help="Override ledger file path")
    args = p.parse_args()

    if args.list:
        return list_lessons(args.path)
    if not (args.title and args.incident and args.rule):
        p.error("Provide --list OR all of --title, --incident, --rule.")
    return add_lesson(args.title, args.incident, args.rule, args.gate, args.scope, args.status, args.path)


if __name__ == "__main__":
    sys.exit(main())
