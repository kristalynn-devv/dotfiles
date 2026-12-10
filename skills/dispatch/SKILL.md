---
name: "dispatch"
description: "Run medium to large work from the project's main session: settle the decisions, slice the work, start a worker session per slice (or Cursor when the user says), file each in a sidebar section for its work stream, follow them, check each result, merge it and report. Use when implement's size gate says medium to large, when a batch of feedback is split into streams (skill feedback), and when the user says to send work out (ส่งงาน, แตก session, เปิด session ทำ, แบ่งงาน, ส่ง brief, /dispatch). Not for small work (built here) or for questions (answered here, or by the advisor)."
---

# dispatch — the main session sends the work, follows it, checks it

The workflow, set by the user 2026-12-10 ("ใช้แบบผสม แก้เลย"): the session the engineer talks to in a project is
that project's **main session**. It discusses, settles and summarises the work, slices it, sends each slice to a
worker, follows the workers, checks and merges what they hand back, and reports. The advisor (`~/WORK/advisor`, skill
`advisor`) keeps knowledge only: wiki, research, answers and a review on request; it sends no work and builds
nothing. This replaced the 2026-11-28 design, where the advisor sliced and dispatched: the app does not let a session
start sessions on a turn another session's message began, so the advisor's workers became invisible subagents, and
two main sessions on one branch ran two patterns at once.

## 0. One main session per project

- The main session is the one the engineer talks to in the project folder. Only it starts workers for that project.
- Before the first dispatch: `list_sessions` and look for another live session in the same repo that has workers in
  flight on the same base branch (`startedBy` it, not archived, working or idle with unmerged branches). Found → say so
  in one line with its link and ask whether to send this work through that one or carry on here; two dispatchers on
  one branch is how work got mixed (tlt-ops, 9–10 ธ.ค. 2569).
- Workers are this session's family: `list_sessions {"linked": true}` lists them.

## 1. Before sending

- **Discuss and summarise here.** Settle every decision (`~/.claude/CLAUDE.md` › Working rules 2a, 4a): the brief
  tells the worker what to do, not what to find out. A cause not yet found is found first, read-only (here or a
  read-only subagent). A question only the engineer can answer is asked here, numbered, pick first.
- **Past knowledge or research** this repo does not settle → ask the advisor (skill `ask-advisor`, Ask: question or
  research) and wait for its answer before briefing.
- **Slice**: each slice is something a worker can build without investigating, with the files it owns. Slices that
  build on each other run in order; slices on separate files may run at once (implement `references/split.md`, the
  risk pass). Say the plan in one line per slice before starting.
- **Worker per slice**:
  - **A worker session** (default): visible in the sidebar, the engineer can open and talk to it.
  - **Cursor** (`cursor-dispatch`) only when the user says so in this conversation (the 2026-11-24 "งานใหญ่ส่ง cursor"
    standing ask ended with the advisor's dispatch role, 2026-12-10). Cursor runs headless: no session to talk to.
- Say the pick in one line: "→ worker session (กลาง/ใหญ่: <why>, <n> slice, กลุ่ม <stream>)".

## 2. Starting a worker session

- `start_session` with `initiation: "user_asked"` (this skill is the engineer's standing word to send work out),
  `context: "fresh"` (never `fork`: it copies this whole conversation), `use_worktree: true` for anything that writes
  code or docs. Two writers never share files; work on the same files waits for the first to land.
- `model: "claude-opus-5-5"`, `effort: "high"` (`~/.claude/CLAUDE.md` › Working rules 4h). The app caps both at this
  session's own; a lower main session gives its own: say so. The user names a model → that one.
- `source_branch` = the repo's coding base branch as its CLAUDE.md or memory names it (tlt-ops: `features/toll`, the
  user 2026-11-24), else the dev branch. `~/WORK/advisor/projects.md` lists them too.
- Before the call: a bold title line and one sentence on what the session will do. Several at once: `mark_chapter`
  first, and independent slices start together.
- **The start is refused** on a turn that another session's message or an automated event began (e.g. this session
  woken by a worker's note). Don't retry: say in one line which slice waits and start it on the engineer's next turn,
  or, when the engineer is away and the slice should not wait, `start_session` with `initiation: "own_initiative"`
  and the full brief, so it waits as a card for one click.

### Sidebar section: one per work stream

The user 2026-11-20: "ทุกครั้งที่มีการส่งไปเปิด session ให้ว่าสิ่งที่ส่งเป็นกลุ่มไหนก็สร้างไว้". The sidebar calls
groups "sections"; the tools are `list_groups`, `create_group`, `move_sessions`.

- A work stream is the story, feature, feedback batch or HANDOFF heading the work serves (e.g. «week3 feedback»,
  «เลิกผูกเครื่องหน้าบูธ»), not the single slice.
- `list_groups` first; reuse a section that names the stream, create one only when none fits, named in the user's
  words.
- Workers this session starts are nested under it, and `move_sessions` moves a nested row only with its parent. So
  the section holds **this main session together with its workers**: move `self` into the stream's section when the
  first worker of that stream starts, and the workers go with it. A main session that serves several streams at once
  stays in the first one's section; say the stream in each worker's title (e.g. `toll: …`) instead.
- The brief names the section (`Group:`), so a nested session the worker starts at ~500k is filed with it.
- Say the section in the line announcing the session, e.g. "→ กลุ่ม week3 feedback".

### Brief template

```
Goal: <one sentence, in the user's words where possible>
Repo / area: <repo path, files + lines, HANDOFF heading if resuming>
Group: <sidebar section of this work stream; a nested session you start goes into it too>
Decisions already made: <each with the user's words and date>
The change: <exact behaviour, UI copy, data rules>
Not yours: <slices other workers own, files to leave alone>
Done when: <the narrow tests for the touched paths, screens to match, data to hold>
Checks: light check only, high-risk included: build, lint/type-check of the touched code, the tests for the touched
paths. Do not run the whole suite or the full e2e; the main session runs it once on the finished work.
Rules: build through skill implement (`~/.claude/CLAUDE.md` › Working rules 10); you are a worker, skip its size gate.
At ~500k context follow `~/.claude/CLAUDE.md` › Working rules 4d/4e: safe stop, HANDOFF, fresh nested session, never
fork. Commit on your branch in your worktree and hand back; do not merge or push (the main session merges).
A question you cannot answer from the brief → stop and ask it in your report, with options and your pick.
Report back: branch + commit hashes, checks run with results, what is left or parked and why.
Reply language to the user: Thai.
```

## 3. While workers run

- Do not poll. A worker's turn ending reaches this session as a `<side-sessions-event>` note.
- Stay free for the engineer meanwhile: questions, small work, the next slice's decisions.
- A follow-up on a worker's slice (a fix after the check, an answer to its question) goes to **that** session with
  `SendMessage` (its `local_…` id), never to a new one.
- Every progress update carries the table of workers and agents (`~/.claude/CLAUDE.md` › Working rules 7): what each
  does, worktree/branch, state. `list_sessions {"linked": true}` before writing it.

## 4. Checking and merging

A note is the worker's report, not proof. Before telling the engineer it is done:

1. Read the diff on its branch (`git log`, `git diff <base>..<branch>`) against the brief.
2. Re-run the light check (`~/.claude/CLAUDE.md` › Working rules 6) on what changed: build, typecheck, the relevant
   tests. **The whole check (the CI jobs before deploy, e2e included) runs once per piece of work, here**: for
   high-risk work on the base branch after the last slice is merged, before reporting done; otherwise at "push".
   Workers never run it (the user 2026-12-10: "แก้เลย", after a 3-hour build where every builder ran the full e2e).
   A test that fails, then passes on a rerun with nothing changed, is flaky: record it in the repo's HANDOFF, don't
   rerun it in a loop. Money work → item 14's round walk and every place a figure shows.
3. High-risk work (security, money, user data, hard to undo) → the review round (`~/.claude/CLAUDE.md` › Working rules
   5) before merging: a reviewer subagent here, or the advisor when past decisions matter (`ask-advisor`, Ask: review).
4. UI → compare with the prototype; wording/layout change → grep the old word on that screen and its neighbours
   (`~/.claude/CLAUDE.md` › The dev, drift).
5. A finding is a hypothesis until the code or data shows it can happen; drop what the data rules out. Real findings →
   back to the same worker with `SendMessage`, as an exact change (files, lines, what done looks like); check again.
6. Passed → `git merge --no-ff <branch>` into the base branch (`~/.claude/CLAUDE.md` › Git: merge locally, push only on
   the word), then remove that worker's worktree and branch as the repo's memory says.
7. A decision or finding worth keeping across sessions (why a route was chosen, a rule the engineer set) → send it to
   the advisor to file in the wiki (`ask-advisor`, Ask: file), so the next session starts from it.

Report to the engineer in Thai, one consolidated answer: what was checked, where, the result, what was merged (hash,
branch), what is left compared with the requirement or story.

## 5. This session's context

The 500k rule (`~/.claude/CLAUDE.md` › Working rules 4d/4e) applies here too. Before moving: write the workers in
flight (ids, slices, branches, state) and checks pending to the repo's `HANDOFF.md`, so the fresh main session takes
over the family; tell each running worker the new session's id.
