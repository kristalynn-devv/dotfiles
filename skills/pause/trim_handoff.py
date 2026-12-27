#!/usr/bin/env python3
"""Move old sections of a large HANDOFF.md into HANDOFF-archive.md beside it. Nothing is deleted.

usage: trim_handoff.py <HANDOFF.md> [--limit-kb 300] [--days 7] [--dry-run]

A section (a "# " or "## " heading and its text) moves when the newest date in it is older than --days. One with no date
follows the section above it. It never moves the file's first section, a "# HANDOFF" title, or the sections /resume reads
by name.
"""
import argparse, datetime as dt, os, re, sys

MONTHS = {m: i for i, m in enumerate(
    "ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค.".split(), 1)}
THAI = re.compile(r"(?<!\d)(\d{1,2}) (" + "|".join(map(re.escape, MONTHS)) + r")(?: (25\d\d|\d\d(?![\d:.])))?")
ISO = re.compile(r"(?<!\d)(20\d\d)-(\d\d)-(\d\d)(?!\d)")
KEEP = re.compile(r"# HANDOFF\b|#{1,2} (Stopped at|Pending decision|Goal|Context|Steps|State|External effects|Running in background|"
                  r"Decisions|Tried & rejected|Next action|Blockers|Resume with|Notes from /pause|Log|Queue)\b")
OPEN = re.compile(r"- \[ \]|⏸|⏳|ยังไม่|รอผู้ใช้|รอทีม|รอคำตอบ|ค้าง|not fixed|TODO")
START, END = "<!-- index:start -->", "<!-- index:end -->"


def split(text):
    """Sections, ignoring '#' lines inside code fences."""
    parts, cur, fence = [], [], False
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and re.match(r"#{1,2} ", line) and cur:
            parts.append("".join(cur)); cur = []
        cur.append(line)
    return parts + ["".join(cur)] if cur else parts


def newest(text, today):
    found = []
    def add(y, m, d):
        try: day = dt.date(y, m, d)
        except ValueError: return
        if day <= today: found.append(day)
    for y, m, d in ISO.findall(text): add(int(y), int(m), int(d))
    for d, m, y in THAI.findall(text):
        if y: add(int(y) - 543 if len(y) == 4 else int(y) + 2500 - 543, MONTHS[m], int(d))
        else:  # no year: the latest one that is not in the future
            add(today.year, MONTHS[m], int(d)); add(today.year - 1, MONTHS[m], int(d))
    return max(found, default=None)


def read(path):
    with open(path, encoding="utf-8", newline="") as f: return f.read()


def write(path, text):
    with open(path + ".tmp", "w", encoding="utf-8", newline="") as f: f.write(text)
    os.replace(path + ".tmp", path)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("file"); a.add_argument("--limit-kb", type=int, default=300)
    a.add_argument("--days", type=int, default=7); a.add_argument("--dry-run", action="store_true")
    a.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    o = a.parse_args()
    before = os.stat(o.file)
    if before.st_size <= o.limit_kb * 1024:
        return print(f"{before.st_size // 1024} KB, within {o.limit_kb} KB: nothing to do")
    text, cut = read(o.file), o.today - dt.timedelta(days=o.days)
    keep, move, above = [], [], None
    for i, p in enumerate(split(text)):
        if i == 0 or KEEP.match(p): keep.append(p); continue
        above = newest(p, o.today) or above
        (move if above and above < cut else keep).append(p)
    if not move: return print(f"{before.st_size // 1024} KB, but no section is older than {o.days} days: nothing moved")
    size = sum(len(p.encode()) for p in move) // 1024
    if o.dry_run: return print(f"would move {len(move)} of {len(move) + len(keep)} sections, {size} KB")

    path = os.path.join(os.path.dirname(os.path.abspath(o.file)), "HANDOFF-archive.md")
    move = [p if p.endswith("\n") else p + "\n" for p in move]
    index = "".join(f"- {'⚠ ' if OPEN.search(p) else ''}{p.splitlines()[0].lstrip('# ').strip()}\n" for p in move)
    old = read(path) if os.path.exists(path) else (
        "# HANDOFF archive\n\nหัวข้อเก่าที่ย้ายออกจาก HANDOFF.md ตามอายุ ไม่ได้แปลว่างานจบแล้ว ข้อความไม่ถูกแก้ · "
        "⚠ = อาจมีเรื่องค้าง ให้เทียบกับโค้ดก่อนทำ · กลับมาทำต่อ ให้ย้ายหัวข้อกลับ\n\n")
    block = f"{START}\n**ย้ายเมื่อ {o.today}**\n\n{index}{END}\n\n"
    new = (old if old.endswith("\n") else old + "\n") + block + "".join(move)
    pointer = "> **หัวข้อเก่าอยู่ที่ `HANDOFF-archive.md`**"
    rest = "".join(keep)
    if "HANDOFF-archive.md" not in rest[:2000]:
        rest = pointer + " ข้างไฟล์นี้ บางหัวข้อยังมีเรื่องค้าง · ค้นไม่เจอในไฟล์นี้ให้ `grep -n` ทั้งสองไฟล์\n\n" + rest
    now = os.stat(o.file)
    if (now.st_mtime_ns, now.st_size) != (before.st_mtime_ns, before.st_size):
        sys.exit("HANDOFF.md changed while reading: nothing moved, run again")
    write(path, new)  # archive first: a crash in between leaves a duplicate, never a loss
    write(o.file, rest)
    print(f"moved {len(move)} sections, {size} KB, to {path}; HANDOFF.md is now {os.stat(o.file).st_size // 1024} KB")


main()
