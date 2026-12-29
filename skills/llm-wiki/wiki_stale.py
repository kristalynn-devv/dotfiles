#!/usr/bin/env python3
"""List wiki pages whose cited decisions changed after the page was last written. Reads only; no model, no network.

    wiki_stale.py <project> [--days N] [--page NAME]

A code file changes daily and says nothing about a page, so pages are compared with the project's decision rows
(`| TD12 | ...`) or its folder of decision files (`docs/adr/0012-*.md` = ADR-0012, compared by file time, since they may
not be in git). The wiki's SCHEMA.md names them on one line:  Decisions: `path`, `folder/`
Repo and branch come from projects.md. A hit means "read the row again", not "the page is wrong".
"""
import argparse, difflib, os, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(os.environ.get("ADVISOR_ROOT", "~/WORK/advisor")).expanduser()
ROW = re.compile(r"^\|\s*[~*]*([A-Z]{1,3}\d+)[~*]*\s*\|(.*)$", re.M)
WAITING = re.compile(r"รอผู้ใช้|รอคำตอบ|รอบัญชี|ยังไม่ทำซ้ำ|ยังไม่แก้|ยังไม่ลงมือ|ยังรั่ว|[Nn]ot built|Open for the|Asked back|[Ww]aiting (?:on|for)|not pushed")
SHOW = 160


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def project(name):
    for line in (ROOT / "projects.md").read_text().splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 5 and name in (c[0], c[4]):
            repo = Path(c[1]).expanduser()
            branch = c[3] if git(repo, "rev-parse", "--verify", "-q", c[3]) else c[2]
            return repo, branch, ROOT / "wiki" / c[4]
    sys.exit(f"{name}: not in {ROOT / 'projects.md'}")


def rows(repo, rev, files):
    out = {}
    for f in files:
        for key, text in ROW.findall(git(repo, "show", f"{rev}:{f}")):
            out[key] = re.sub(r"\s+", " ", text).strip()
    return out


def records(repo, folders):
    """{id: (last changed, title)} for one-file-per-decision folders."""
    out = {}
    for d in folders:
        for f in (repo / d).glob("[0-9]*-*.md"):
            title = next((x.strip("# ").strip() for x in f.read_text().splitlines() if x.startswith("# ")), f.stem)
            out["ADR-" + f.name.split("-")[0]] = (int(f.stat().st_mtime), title)
    return out


def change(old, new):
    """The first added stretch, so the reader sees what moved without opening the row."""
    for op, _, _, a, b in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op in ("insert", "replace") and b - a > 3:
            return new[max(0, a - 20):a + SHOW]
    return "(text removed)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project")
    ap.add_argument("--days", type=int, help="also list decisions added in the last N days that no page cites, and pages that say something is waiting")
    ap.add_argument("--page", help="only pages whose name contains this")
    a = ap.parse_args()

    repo, branch, wiki = project(a.project)
    if not wiki.is_dir():
        sys.exit(f"{a.project}: no wiki yet")
    schema = wiki / "SCHEMA.md"
    line = re.search(r"^Decisions:(.*)$", schema.read_text() if schema.exists() else "", re.M)
    files = re.findall(r"`([^`]+)`", line.group(1)) if line else []
    folders = [f for f in files if f.endswith("/")]
    files = [f for f in files if f not in folders]
    now = rows(repo, branch, files)
    adr = records(repo, folders)
    if line and not (now or adr):
        sys.exit(f"{a.project}: no decisions found in {files + folders}; check the Decisions line in {schema}")

    cache, cited, hits, waiting = {}, set(), 0, []
    pages = sorted((wiki / "pages").rglob("*.md"))
    for p in pages:
        text = p.read_text()
        ids = set(re.findall(r"\b[A-Z]{1,3}\d+\b", text)) & now.keys()
        adrs = {"ADR-" + n for n in re.findall(r"(?:ADR[- ]?|adr/)(\d+)", text)} & adr.keys()
        cited |= ids | adrs
        if WAITING.search(text):
            waiting.append(p)
        if a.page and a.page not in p.name:
            continue
        written = git(ROOT, "log", "-1", "--format=%ct", "--", str(p.relative_to(ROOT))).strip()
        if not written or not (ids or adrs):
            continue
        rev = git(repo, "rev-list", "-1", f"--before={written}", branch, "--", *files).strip() if ids else ""
        if rev not in cache:
            cache[rev] = rows(repo, rev, files) if rev else {}
        moved = [k for k in ids if cache[rev].get(k) != now[k]]
        later = sorted(k for k in adrs if adr[k][0] > int(written))
        if moved or later:
            hits += 1
            print(f"CHECK {p.relative_to(wiki)}")
            for k in sorted(moved, key=lambda k: int(re.sub(r"\D", "", k))):
                was = cache[rev].get(k)
                print(f"  {k}: " + (f"…{change(was, now[k])}…" if was else f"new row: {now[k][:SHOW]}"))
            for k in later:
                print(f"  {k}: file changed since · {adr[k][1][:SHOW]}")
    if not line:
        print(f"{a.project}: no Decisions line in SCHEMA.md, so nothing to compare; check the page against the project's docs by hand")
    else:
        print(f"{hits} of {len(pages)} pages to check" + (f" against {branch}" if files else ""))

    if a.days:
        if line:
            print(f"\nAdded in the last {a.days} days, cited by no page (ADR files: changed in that time):")
            for k, (at, title) in sorted(adr.items()):
                if at > time.time() - a.days * 86400 and k not in cited:
                    print(f"  {k}: {title[:SHOW]}")
        if files:
            rev = git(repo, "rev-list", "-1", f"--before={a.days} days ago", branch, "--", *files).strip()
            before = rows(repo, rev, files) if rev else {}
            for k in [k for k in now if k not in before and k not in cited]:
                print(f"  {k}: {now[k][:SHOW]}")
        print("\nPages that say something is waiting or not done:")
        for p in waiting:
            print(f"  {p.relative_to(wiki)}: " + " · ".join(sorted(set(WAITING.findall(p.read_text())))))


if __name__ == "__main__":
    main()
