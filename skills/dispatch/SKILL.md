---
name: "dispatch"
description: "Send work out only when the engineer says so (ส่งงาน, ส่ง cursor, แตก session, แบ่งงานให้ worker, /dispatch): slice it, send each slice to the builder set in Working rules 4g (for now Cursor), each in its own worktree, check each result, merge it into the base branch and report once when done or blocked. Runs in the session the engineer said it in, or in the advisor when the work was sent there. Not the default: the main session runs the build itself, small changes itself and larger ones through the builder (~/.claude/CLAUDE.md › Working rules 4g)."
---

# dispatch — send work out, only on the engineer's word

Not the default: the main session builds work itself (`~/.claude/CLAUDE.md` › Working rules 4g; the user 2026-12-15,
brief "ปรับ workflow ให้เร็วขึ้น": "ตัวหลักทำเองเป็นค่าเริ่มต้น"; replaces the 2026-12-14/15 "advisor sends every
slice to Cursor"). This skill runs when the engineer says to send work out, in the session where they said it, or in
the advisor when the work was sent there with the engineer's words quoted.

Workers are the builder named in Working rules 4g: for now **Cursor** (`cursor-dispatch`, `--model auto`; the user
2026-12-26: "ใช้ cursor-dispatch implement แทน sonnet ไปก่อน"), a **Sonnet subagent** when Cursor cannot run. In the
advisor they cannot be sessions: the app refuses `start_session` on a turn another session's message began. Where
the work is followed: the table (advisor §4, or this session's HANDOFF), and one report when done or blocked.

## 1. Before sending

- **Read what came**: the ask-advisor message (decisions with the engineer's words and dates, files found, open
  questions), the repo's CLAUDE.md, memory and HANDOFF, and the wiki (advisor §1).
- **Settle every decision** (`~/.claude/CLAUDE.md` › Working rules 2a, 4a): the brief tells the worker what to do, not
  what to find out. A cause not yet found is found first, read-only (here or a read-only subagent). A question only
  the engineer can answer → to the sending session, numbered, pick first; slices that do not depend on it go ahead.
- **Slice**: each slice is something a worker can build without investigating, with the files it owns, files + lines
  and the exact change. A slice expected to take over 30 minutes is cut again.
  Slices that build on each other run in order; slices on separate files may run at once, at most 3 workers
  (implement `references/split.md`, the risk pass). Two workers never own the same file at once.
- **Every slice sent out goes to 4g's builder** (`~/.claude/CLAUDE.md` › Working rules 4g), any size or risk:

  | Case | Worker |
  |---|---|
  | every slice | Cursor, `cursor-dispatch`, `--model auto` |
  | Cursor cannot run (not logged in, unreachable, quota) | Sonnet subagent, `model: "sonnet"`; say so |
  | a slice that failed its check twice | re-check the brief's assumptions; then the advisor or the engineer |

  High-risk slices (money, security, user data, migration) go to the same worker, and get the review round (§4.3).
  The engineer names a worker or model → that one.
- Write the plan into the table (advisor §4) before starting, one row per slice: "<slice> → Cursor (or Sonnet: why),
  branch <name>".

## 2. Starting a worker

**The worktree, made here first**, in the project repo, from its coding base branch (the repo's CLAUDE.md or memory;
`~/WORK/advisor/projects.md` › base; tlt-ops: `features/toll`, the user 2026-11-24):

```
git -C <repo> worktree add -b claude/<slug> <repo>/.claude/worktrees/<slug> <base>
git -C <repo>/.claude/worktrees/<slug> log --oneline -1
```

(`Agent`'s own `isolation: "worktree"` would cut it from the advisor repo, not the project.)

**Sonnet subagent** (fallback): `Agent` with `subagent_type: "general-purpose"`, `model: "sonnet"`, `run_in_background: true`,
`description` naming the slice, and the brief below as `prompt`. Independent slices start in one message.

**Cursor**: `cursor-dispatch` with the same brief, `--workspace` = the worktree.

Update the table (advisor §4): slice, worker, branch. No message to the sending session (advisor §4).

### Brief template

```
Goal: <one sentence, in the user's words where possible>
Repo / worktree: <absolute worktree path> on branch <claude/slug>, cut from <base>. Work only in this folder.
Files + change: <files + lines, the exact behaviour, UI copy, data rules>
Decisions already made: <each with the user's words and date>
Not yours: <slices other workers own, files to leave alone>
Done when: <the narrow tests for the touched paths, screens to match, data to hold>
Checks: light check only: build, lint/type-check of the touched code, the unit tests of the files you changed. No e2e and
no whole suite: the sender runs the changed screens' e2e once on the finished work. Report each command and its result.
Rules: build through skill implement (`~/.claude/CLAUDE.md` › Working rules 10); you are a worker, skip its gate.
Wording a user reads → skill humanizer first (Working rules 12c). antd → tokens only (12a). No hardcoded values (13).
Commit on your branch, one commit per piece, no AI trailer; do not merge or push.
A question you cannot answer from the brief → stop and put it in your report, with options and your pick. Never ask the user
yourself, by question, button or card: the sender asks (Working rules 4i).
Report back: branch + commit hashes, checks run with results, what is left or parked and why.
```

## 3. While workers run

- Do not poll. A subagent's end arrives as a task notification; Cursor's as its process ending (cursor-dispatch).
- Stay free for messages from project sessions meanwhile.
- A fix on a slice goes to **the same worker**: `SendMessage` to the subagent's id, or Cursor's `--resume <session>`.
- Every change of state → the table only; the sending session hears at done or blocked (advisor §4).

## 4. Checking and merging

A worker's report is not proof. Before telling anyone a slice is done:

1. Read the diff on its branch (`git -C <repo> log`, `git diff <base>..<branch>`) against the brief.
2. Re-run the light check (`~/.claude/CLAUDE.md` › Working rules 6) on what changed: build, typecheck, the relevant
   tests. **The whole check (the CI jobs before deploy) runs once, at "push"** (`~/.claude/CLAUDE.md` › Working rules 6), not per slice or per piece. Workers never run it (the user 2026-12-10). A test that fails, then passes on a rerun with nothing changed, is
   flaky: record it in the repo's HANDOFF, don't loop. Money work → item 14's round walk and every place a figure shows.
3. High-risk work → the review round (`~/.claude/CLAUDE.md` › Working rules 5) before merging: a reviewer subagent
   (Opus), against the brief and the wiki's past decisions.
4. UI → compare with the prototype; wording/layout change → grep the old word on that screen and its neighbours
   (`~/.claude/CLAUDE.md` › The dev, drift).
5. A finding is a hypothesis until the code or data shows it can happen; drop what the data rules out. Real findings →
   back to the same worker as an exact change; check again. Two failed rounds → §1's last row.
6. Passed → in the repo's main checkout on the base branch: `git merge --no-ff <branch>` (`~/.claude/CLAUDE.md` › Git:
   merge locally, push only on the engineer's quoted word), then `git worktree remove <path>` and `git branch -d
   <branch>` (never `--force`). The main checkout not on the base branch, or holding another session's uncommitted
   changes in files the merge touches → don't merge; tell the sending session and park the slice.
7. Decisions and findings worth keeping → the wiki (advisor §3).

Report to the sending session in Thai, one consolidated answer per piece of work: what was checked, the result, what
was merged (hash, branch), what is left compared with the requirement or story, and the table.

## 5. Run-to-the-end lists and feedback

- A list the engineer said to run to the end ("รันให้จบ", "autopilot"): slices run in blocking order without
  stopping; a question → pick or park, logged in the repo's HANDOFF; questions reach the sending session once, at the
  end (implement `references/autopilot.md`).
- A feedback batch (skill `feedback`): one worker per work stream; checked per item against the verbatim text.
