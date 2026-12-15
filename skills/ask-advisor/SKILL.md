---
name: "ask-advisor"
description: "From a project session, send to the project's advisor session (~/WORK/advisor) everything a discussion sums up: decisions to file and work to build (the advisor slices it, sends it to workers, checks, merges and reports back here when done or blocked). Also questions, research, reviews, a status check and the engineer's push. Use, unasked, whenever a discussion in a project session is summed up or the next step is building code; and when the engineer says to ask / send to / check with the advisor (ถาม advisor, ส่ง advisor, ส่งงาน, งานถึงไหน, /ask-advisor)."
---

# ask-advisor — the project session's line to the advisor

Set by the user 2026-12-14 ("session ที่คุย คุยไปปกติ แต่เมื่อสรุปแล้ว ส่งให้ advisor ทุกอย่าง แล้วถึงตอน implement ให้
advisor แยกแต่ละงานเอง และเราสามารถตามงานจาก session ที่ส่ง หรือตามจาก advisor ได้" → "เอาแบบนี้ แก้เลย"). The engineer
talks here as usual; the advisor (its own repo, `~/WORK/advisor`, skill `advisor`) keeps the wiki and runs the build
(skill `dispatch`).

## When to send

- **A discussion is summed up** → send the summary, unasked (Ask: summary): every decision with the engineer's words
  and date, and the work if there is any. Say in one line that it was sent.
- **The next step is editing code** → don't build here; send it (Ask: work). Exception: the engineer said in this
  conversation to build it here (`~/.claude/CLAUDE.md` › Working rules 10, implement's gate).
- **The engineer asks where the work is** → answer from the advisor's reports already in this conversation; for a
  fresh table, Ask: status.
- **The engineer says "push"** → Ask: push, quoting the engineer's words; the advisor owns the merges.
- **Question, research, review, file** → as before: what this repo cannot answer, a high-risk diff against past
  decisions, a decision worth keeping.
- Before sending, search here first (`~/.claude/CLAUDE.md` › Working rules 2a) and put what was found in the message,
  so the advisor does not redo it. Settle here what only the engineer can decide: the brief carries decisions, not
  questions.

## Sending

1. Find this project's advisor (one per project, the user 2026-12-10: "แยก session ต่อโปรเจค"): `<project>` = the
   `wiki` column of this repo's row in `~/WORK/advisor/projects.md` (no row → the repo folder name in kebab-case; the
   advisor adds the row). `mcp__ccd_session_mgmt__list_sessions` and look for a session titled `advisor-<project>`
   whose folder is `~/WORK/advisor` and which is not archived. Found → `SendMessage` with `to` = its `local_…` id. A
   session titled only `advisor` is not this project's advisor.
2. None → start it: `start_session` with `initiation: "user_asked"` (the engineer's word, or this skill's standing
   rule, sent it there), `context: "fresh"`, `cwd: "~/WORK/advisor"` (absolute path), `use_worktree: false`,
   `title: "advisor-<project>"`, `model` and `effort` unset (the advisor is a main session and keeps the user's pick,
   `~/.claude/CLAUDE.md` › Working rules 4h), the message below as its brief, prefixed with "Load skill advisor first;
   you are the advisor for <project>." Before the call: a bold title line and one sentence. Refused (this turn began
   with another session's message) → `initiation: "own_initiative"` with the same brief, and tell the engineer.
3. The message, in this shape:

```
From: <project> session <this session's local_… id>
Repo: <absolute repo path> · base branch <coding base branch> · current branch <branch>
Ask: summary | work | status | push | question | research | review | file
What: <the summary, the work, or the ask; the engineer's words where possible, with the date they said it>
Work (if any): <goal; files + lines found; the exact change; UI copy; what done looks like; prototype or screenshot paths>
Found here already: <files:lines, HANDOFF headings, what was ruled out>
Decisions made: <each with the engineer's words and date>; open: <questions still open, numbered, pick first>
Reply to: this session, in Thai; for work, report here only when done or blocked on the engineer
```

4. Tell the engineer in one line what was sent, linked as [advisor-<project>](#local_<id>).

## After sending

- Do not poll. The advisor's answers and its done / blocked reports arrive as messages; relay each to the engineer in Thai, short,
  with what is left.
- A report is the advisor's word, not proof: before telling the engineer something is done, check the merge is there
  (`git log <base> --oneline -5`).
- A follow-up on the same work (a correction, an answer to its question) goes to the same advisor, quoting the
  engineer's words.
- Carry on with the engineer meanwhile: discussion, the next decisions.
