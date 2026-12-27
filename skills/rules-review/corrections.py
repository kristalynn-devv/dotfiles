#!/usr/bin/env python3
"""List the user's short messages that look like corrections, from Claude Code transcripts. Read-only, local.

usage: corrections.py [--days 7] [--project <text in the folder name>]
"""
import argparse, collections, datetime as dt, glob, json, os, re

LOOKS = re.compile(r"ทำไม|ไม่ใช่|หมายถึง|อีกแล้ว|ตลอด|จำไว้|จดไว้|จดกฎ|ต้องให้|ต้องบอก|บอกบ่อย|ซ้ำ|ลืม|ใครสั่ง|ไม่ได้สั่ง|เช็คให้ครบ|ครบหรือยัง|เหมือนกันทุก")
INJECTED = re.compile(r"<(system-reminder|pasted_content|command-\w+|local-command-\w+)[^>]*>.*?</\1[^>]*>", re.S)


def main():
    a = argparse.ArgumentParser(); a.add_argument("--days", type=int, default=7); a.add_argument("--project", default="")
    o = a.parse_args()
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=o.days)).strftime("%Y-%m-%dT%H:%M")
    found, total = collections.defaultdict(set), 0
    for f in glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl")):
        folder = os.path.basename(os.path.dirname(f))
        if o.project not in folder or "claude-mem" in folder: continue
        if os.path.getmtime(f) < dt.datetime.now().timestamp() - o.days * 86400: continue
        for line in open(f, errors="ignore"):
            if '"type":"user"' not in line or '"tool_result"' in line: continue
            try: e = json.loads(line)
            except ValueError: continue
            if e.get("isSidechain") or e.get("isMeta") or e.get("timestamp", "") < since: continue
            c = (e.get("message") or {}).get("content")
            text = c if isinstance(c, str) else " ".join(b.get("text", "") for b in c or [] if b.get("type") == "text")
            text = " ".join(INJECTED.sub("", text).split())
            if not text or len(text) > 400 or text[0] in "<[" or not re.search("[ก-๙]", text): continue
            total += 1
            if LOOKS.search(text):
                day = dt.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d")
                found[folder.split("-Projects-")[-1].split("-GitHub-")[-1][-40:]].add((day, text[:220]))
    print(f"{total} messages, {sum(map(len, found.values()))} look like corrections, last {o.days} days")
    for folder, rows in sorted(found.items(), key=lambda x: -len(x[1])):
        print(f"\n## {folder} ({len(rows)})")
        for day, text in sorted(rows): print(f"- {day} {text}")


main()
