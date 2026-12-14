---
name: "dispatch"
description: "The advisor's build loop: take settled work from a project session, slice it, send each slice to a worker by size (small to medium → Sonnet subagent, large → Cursor, high-risk → Opus subagent), each in its own worktree in the project repo, follow them, check each result, merge it into the base branch, and report every step back to the sending session. Use in the advisor session when an ask-advisor message carries work or a summary with work, when a batch of feedback arrives from a project session (skill feedback), and when the engineer tells the advisor to build (ส่งงาน, แบ่งงาน, แยกงาน, /dispatch). Not run in a project session: there, send the work to the advisor (ask-advisor)."
---

# dispatch — the advisor slices, sends, checks, merges, reports

Set by the user 2026-12-14 ("ถึงตอน implement ให้ advisor แยกแต่ละงานเอง และเราสามารถตามงานจาก session ที่ส่ง หรือตาม
จาก advisor ได้" · "งานใหญ่ส่ง cursor งานเล็ก-กลางส่ง sonnet" → "เอาแบบนี้ แก้เลย"). Runs in the project's advisor
session (skill `advisor`). Replaces the 2026-12-10 design, where each project's main session dispatched worker
sessions: two main sessions on one branch ran two patterns at once, and one advisor per project is one dispatcher.

Workers are **subagents and Cursor, not sessions**: the app refuses `start_session` on a turn another session's
message began, and the advisor's turns begin that way. The cost: workers do not show in the sidebar, so the advisor's
table (advisor §4) and its reports to the sending session are how the engineer follows them.

## 1. Before sending

- **Read what came**: the ask-advisor message (decisions with the engineer's words and dates, files found, open
  questions), the repo's CLAUDE.md, memory and HANDOFF, and the wiki (advisor §1).
- **Settle every decision** (`~/.claude/CLAUDE.md` › Working rules 2a, 4a): the brief tells the worker what to do, not
  what to find out. A cause not yet found is found first, read-only (here or a read-only subagent). A question only
  the engineer can answer → to the sending session, numbered, pick first; slices that do not depend on it go ahead.
- **Slice**: each slice is something a worker can build without investigating, with the files it owns, files + lines
  and the exact change. Slices that build on each other run in order; slices on separate files may run at once
  (implement `references/split.md`, the risk pass). Two workers never own the same file at once.
- **Size each slice and pick its worker** (`~/.claude/CLAUDE.md` › Working rules 4h):

  | Slice | Worker |
  |---|---|
  | small to medium (one area, about 1–10 files, decisions all made) | Sonnet subagent, `model: "sonnet"` |
  | large (many layers, long build, or many files in one stream) | Cursor, `cursor-dispatch`, `--model auto` |
  | high-risk, any size: money, security, user data, migration, hard to undo | Opus subagent, `model: "opus"`, or Cursor; never Sonnet |
  | a Sonnet slice that failed its check twice | Opus subagent, with what was found |

  The engineer names a worker or model → that one.
- Say the plan to the sending session before starting, one line per slice: "<slice> → Sonnet / Opus / Cursor
  (<why>), branch <name>".

## 2. Starting a worker

**The worktree, made here first**, in the project repo, from its coding base branch (the repo's CLAUDE.md or memory;
`~/WORK/advisor/projects.md` › base; tlt-ops: `features/toll`, the user 2026-11-24):

```
git -C <repo> worktree add -b claude/<slug> <repo>/.claude/worktrees/<slug> <base>
git -C <repo>/.claude/worktrees/<slug> log --oneline -1
```

(`Agent`'s own `isolation: "worktree"` would cut it from the advisor repo, not the project.)

**Subagent** (Sonnet or Opus): `Agent` with `subagent_type: "general-purpose"`, `model`, `run_in_background: true`,
`description` naming the slice, and the brief below as `prompt`. Independent slices start in one message.

**Cursor**: `cursor-dispatch` with the same brief, `--workspace` = the worktree; this rule is the user's standing ask
for large work (2026-12-14).

Update the table (advisor §4) and tell the sending session: slice, worker, branch.

### Brief template

```
Goal: <one sentence, in the user's words where possible>
Repo / worktree: <absolute worktree path> on branch <claude/slug>, cut from <base>. Work only in this folder.
Files + change: <files + lines, the exact behaviour, UI copy, data rules>
Decisions already made: <each with the user's words and date>
Not yours: <slices other workers own, files to leave alone>
Done when: <the narrow tests for the touched paths, screens to match, data to hold>
Checks: light check only: build, lint/type-check of the touched code, the tests for the touched paths. Do not run the
whole suite or the full e2e; the advisor runs it once on the finished work.
Rules: build through skill implement (`~/.claude/CLAUDE.md` › Working rules 10); you are a worker, skip its gate.
Wording a user reads → skill humanizer first (Working rules 12c). antd → tokens only (12a). No hardcoded values (13).
Commit on your branch, one commit per piece, no AI trailer; do not merge or push.
A question you cannot answer from the brief → stop and put it in your report, with options and your pick.
Report back: branch + commit hashes, checks run with results, what is left or parked and why.
```

## 3. While workers run

- Do not poll. A subagent's end arrives as a task notification; Cursor's as its process ending (cursor-dispatch).
- Stay free for messages from project sessions meanwhile.
- A fix on a slice goes to **the same worker**: `SendMessage` to the subagent's id, or Cursor's `--resume <session>`.
- Every change of state → the table and a short note to the sending session (advisor §4).

## 4. Checking and merging

A worker's report is not proof. Before telling anyone a slice is done:

1. Read the diff on its branch (`git -C <repo> log`, `git diff <base>..<branch>`) against the brief.
2. Re-run the light check (`~/.claude/CLAUDE.md` › Working rules 6) on what changed: build, typecheck, the relevant
   tests. **The whole check (the CI jobs before deploy, e2e included) runs once per piece of work, here**: for
   high-risk work on the base branch after the last slice is merged, before reporting done; otherwise at "push".
   Workers never run it (the user 2026-12-10). A test that fails, then passes on a rerun with nothing changed, is
   flaky: record it in the repo's HANDOFF, don't loop. Money work → item 14's round walk and every place a figure shows.
3. High-risk work → the review round (`~/.claude/CLAUDE.md` › Working rules 5) before merging: a reviewer subagent
   (Opus), against the brief and the wiki's past decisions.
4. UI → compare with the prototype; wording/layout change → grep the old word on that screen and its neighbours
   (`~/.claude/CLAUDE.md` › The dev, drift).
5. A finding is a hypothesis until the code or data shows it can happen; drop what the data rules out. Real findings →
   back to the same worker as an exact change; check again. Two failed rounds on Sonnet → an Opus subagent (§1).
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
