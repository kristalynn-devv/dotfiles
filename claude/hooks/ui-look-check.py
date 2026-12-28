#!/usr/bin/env python3
"""Stop hook with two checks: changed screens were looked at, and the work was finished before reporting (see `unfinished`).

1. A turn that changed a screen does not end until the screen has been looked at.

Counts as a change: Edit/Write on a UI file in this turn, a shell command that writes one, or UI files a Cursor build of this session brought back
(cursor-dispatch/dispatch.sh leaves their list in ~/.claude/state/ui-changed/<session id>).
Counts as a look: an image read, a browser or simulator screenshot, or a check handed to an agent or the tester.
2. A turn that worked with tools does not end on "not checked / not tried / not fixed yet", or on asking whether to check or fix,
when it gives no reason, nor on advising a fix it could make. Read from the wrap-up box and the closing message.
It stops the turn once at most, and any error lets the turn end.
"""
import datetime, json, os, re, sys

UI = re.compile(r"\.(vue|tsx|jsx|svelte|css|scss|less)$")
SKIP = re.compile(r"(\.(spec|test|stories)\.|/(tests?|e2e|__tests__|scratchpad|\.scratch|node_modules|dist)/|\.d\.ts$)")
IMAGE = re.compile(r"\.(png|jpe?g|webp|heic)$", re.I)
HANDED = re.compile(r"screenshot|playwright|หน้าจอ|ภาพ|ui-rules|tester", re.I)
EXT = r"\.(?:vue|tsx|jsx|svelte|css|scss|less)"
PATH = r"[\w@~$./\[\]{}()-]+" + EXT
# how a shell command writes a file: in place, by redirection, or a script that opens a quoted path
IN_PLACE = re.compile(r"\b(?:sed\s+(?:-\w+\s+)*-i|perl\s+-\w*i|tee)\b[^\n;|&]*")
REDIRECT = re.compile(r">\s*['\"]?(" + PATH + r")\b")
QUOTED = re.compile(r"['\"](" + PATH + r")['\"]")
SCRIPT = re.compile(r"write_text\(|\.write\(|writeFileSync")
# "not checked/tried/fixed yet"; "nothing was changed" after a question is a plain fact and passes
LEFT = re.compile(r"ยังไม่(?:ได้|เคย)*\s*(?:ตรวจ|ลอง|ทดสอบ|เช็ค|เช็ก|พิสูจน์|ยืนยัน|เปิดดู|ดูบนจอ|ดูจอ|วัด|ไล่ดู|แก้(?!อะไร|ไฟล์|กฎ|ไข))")
OFFER = re.compile(r"^(?:จะ|ให้|อยาก|ต้องการ|เริ่ม|ผม|\s)*(?:แก้|ตรวจ|เช็ค|เช็ก|ลอง|ทดสอบ).*(?:ไหม|มั้ย|ก่อน|หรือไม่)")
REASON = re.compile(r"เพราะ|เนื่องจาก|กำลัง|รอ(?![บงยก]|คำตอบ|คำสั่ง|คุณ(?:เลือก|ตอบ|สั่ง|ตัดสิน))|ต้องให้คุณ|ต้องใช้|ตามที่คุณ|ตามที่สั่ง|(?:เครื่อง|เงิน|งาน|จอ|บูธ|QR|บัตร|สแกน)[^ ]{0,20}\s?[^ ]{0,12}จริง|production|นอกขอบเขต")
# a fix put to the user as advice or a choice, in the message instead of the box's question
ADVISED = re.compile(r"(?:แนะนำ|เสนอ)ให้แก้|เลือกว่าจะแก้[^\n]{0,40}(?:ไหม|มั้ย|หรือไม่)")
TAIL = 6_000_000  # bytes of transcript read, enough for a long turn


def is_ui(path): return bool(UI.search(path)) and not SKIP.search(path)


def written(name, given):
    """UI files this call writes."""
    if name in ("Edit", "Write"): paths = [given.get("file_path", "")]
    elif name == "Bash":
        cmd = given.get("command", "")
        paths = REDIRECT.findall(cmd) + [p for part in IN_PLACE.findall(cmd) for p in re.findall(PATH + r"\b", part)]
        if SCRIPT.search(cmd): paths += QUOTED.findall(cmd)
    else: paths = []
    return [p for p in paths if is_ui("/" + p)]


def really_written(path, cmd, cwd, when):
    """A shell command only hints at a write: the file must exist and have been modified since the command started."""
    values = dict(re.findall(r"(?:^|[\s;])(\w+)=['\"]?([~/][^\s;'\"]*)", cmd))
    def full(p): return os.path.expanduser(re.sub(r"\$\{?(\w+)\}?", lambda m: values.get(m[1], m[0]), p))
    dirs = [cwd or "/"]
    for d in re.findall(r"\bcd\s+['\"]?([^\s;&|'\"]+)", cmd): dirs += [os.path.join(base, full(d)) for base in dirs[:4]]
    start = datetime.datetime.fromisoformat(when.replace("Z", "+00:00")).timestamp()
    return any(os.path.isfile(f) and os.path.getmtime(f) >= start - 2 for f in (os.path.join(d, full(path)) for d in dirs))


def is_look(name, given):
    if name == "Read": return bool(IMAGE.search(given.get("file_path", "")))
    text = json.dumps(given, ensure_ascii=False)
    if name.endswith("__computer"): return given.get("action") in ("screenshot", "zoom")
    if name.endswith("__browser_batch"): return '"screenshot"' in text or '"zoom"' in text
    if "Simulator" in name: return given.get("action") == "screenshot"
    return name in ("Agent", "SendMessage") and bool(HANDED.search(text))


def turn(path):
    """Entries since the user's last message, oldest first."""
    with open(path, "rb") as f:
        f.seek(max(0, os.path.getsize(path) - TAIL))
        lines = f.read().decode("utf-8", "ignore").splitlines()
    out = []
    for line in reversed(lines):
        try: e = json.loads(line)
        except ValueError: continue
        if e.get("isSidechain") or e.get("type") not in ("user", "assistant"): continue
        content = (e.get("message") or {}).get("content")
        if e["type"] == "user":
            result = isinstance(content, list) and any(b.get("type") == "tool_result" for b in content if isinstance(b, dict))
            if not result and not e.get("isMeta"): break
            continue
        out += [(e.get("timestamp", ""), e.get("cwd", ""), b) for b in content or [] if isinstance(b, dict) and b.get("type") == "tool_use"]
    return out[::-1]


def unfinished(calls, last):
    """The phrases that report work left undone without saying why."""
    boxes = [b.get("input") or {} for _, _, b in calls if b["name"].endswith("wrap_up")]
    if not [b for _, _, b in calls if not b["name"].startswith("mcp__ccd_turn__")]: return []  # a conversation, no work done
    recap, ask = (boxes[-1].get("recap", ""), boxes[-1].get("ask", "")) if boxes else ("", "")
    found = []
    for text, looks in ((recap, (LEFT,)), (last, (LEFT, ADVISED))):
        for m in (m for look in looks for m in look.finditer(text)):
            if not REASON.search(text[max(0, m.start() - 60):m.end() + 60]): found.append(text[m.start():m.end() + 30].strip())
    if ask and OFFER.search(ask) and not REASON.search(recap): found.append(ask)
    return found[:3]


def main():
    given = json.load(sys.stdin)
    if given.get("stop_hook_active"): return
    calls = turn(given["transcript_path"])
    reasons = [r for r in (screens(given, calls), finish(given, calls)) if r]
    if reasons: print(json.dumps({"decision": "block", "reason": "\n\n".join(reasons)}, ensure_ascii=False))


def finish(given, calls):
    found = unfinished(calls, given.get("last_assistant_message") or "")
    if found: return (
        "The report leaves work undone: " + " | ".join(found) + ". The user's rule (CLAUDE.md, \"Finish, then report once\"): check what you can "
        "check and fix what you found in the work they ordered, and any bug found on the way, all of it, now; then report once, with every remaining decision in one "
        "numbered list, pick first. End as it is only when it needs the user (money, production, deleting data, a real choice), they "
        "asked only a question, or your role does not edit (tester, advisor, reviewer): then give the reason in one line.")


def screens(given, calls):
    changed, looked = {}, ""
    for when, cwd, b in calls:
        given_to = b.get("input") or {}
        for path in written(b["name"], given_to):
            if b["name"] != "Bash" or really_written(path, given_to["command"], cwd, when): changed[path] = when
        if is_look(b["name"], given_to): looked = max(looked, when)
    pending = [p for p, when in changed.items() if when > looked]
    state = os.path.expanduser(f"~/.claude/state/ui-changed/{given.get('session_id', '')}")
    if given.get("session_id") and os.path.isfile(state):
        made = datetime.datetime.fromtimestamp(os.path.getmtime(state), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
        with open(state, encoding="utf-8") as f: built = [p for p in f.read().split("\n") if is_ui("/" + p)]
        if made > looked: pending += built
        os.remove(state)  # asked about once
    if not pending: return
    names = ", ".join(sorted({os.path.basename(p) for p in pending})[:6])
    return (
        f"Screen files changed and not looked at since: {names}. Before ending: load skill ui-rules if it is not loaded, open the "
        "changed screens in the real app, take screenshots, go through \"Look before showing\" in ui-rules, fix what fails, "
        "then report. Nothing visible changed, or the app cannot be opened here: say so in one line and end.")


try: main()
except Exception: pass  # never keep a turn open because of this script
