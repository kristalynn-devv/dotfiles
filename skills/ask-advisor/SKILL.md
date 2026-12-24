---
name: "ask-advisor"
description: "From the project's main session, call the project's advisor session (~/WORK/advisor) only when needed: a decision that is hard to reverse (structure, schema, API), a problem not solved after two rounds, high-risk work (auth, money, migration, deleting data), a question the repo cannot answer, research, a review, or a decision to file in the wiki; and work the engineer says to send out. Use in those cases and when the engineer says to ask the advisor (ถาม advisor, ปรึกษา advisor, /ask-advisor). Not for ordinary build work: the main session builds it."
---

# ask-advisor — the project session's line to the advisor

Set by the user 2026-12-15 (brief "ปรับ workflow ให้เร็วขึ้น", `~/.claude/CLAUDE.md` › Working rules 4g): this session
runs the build itself (small changes itself, larger ones through Sonnet subagents, Working rules 4g); the advisor (its own repo, `~/WORK/advisor`, skill `advisor`) keeps the wiki and is called
only when needed.

## When to send

- **A decision that is hard to reverse** — structure, schema, API (Ask: decision).
- **A problem not solved after 2 rounds** — re-check the assumptions here first; still unclear → the advisor (Ask:
  stuck, with the assumptions and what was tried) or the user.
- **High-risk work** — auth, money, migration, deleting data (Ask: review, or decision before starting).
- **A question this repo cannot answer**, research, or a decision worth keeping in the wiki (Ask: question, research,
  file).
- **The engineer says to send work out** (Ask: work, quoting the engineer's words).
- Not for ordinary build work, and not for every summary.
- Before sending, search here first (`~/.claude/CLAUDE.md` › Working rules 2a) and put what was found in the message,
  so the advisor does not redo it.

## Sending

1. Find this project's advisor (one per project, the user 2026-12-10: "แยก session ต่อโปรเจค"): `<project>` = the
   `wiki` column of this repo's row in `~/WORK/advisor/projects.md` (no row → the repo folder name in kebab-case; the
   advisor adds the row). `mcp__ccd_session_mgmt__list_sessions` and look for a session titled `advisor-<project>`
   whose folder is `~/WORK/advisor` and which is not archived. Found → `SendMessage` with `to` = its `local_…` id. A
   session titled only `advisor` is not this project's advisor.
2. None → start it: `start_session` with `initiation: "user_asked"` (the engineer's word, or this skill's standing
   rule, sent it there), `context: "fresh"`, `cwd: "~/WORK/advisor"` (absolute path), `use_worktree: false`,
   `title: "advisor-<project>"`, model and effort per 4h (`~/.claude/CLAUDE.md` › Working rules
   4h), the message below as its brief, prefixed with "Load skill advisor first;
   you are the advisor for <project>." Before the call: a bold title line and one sentence. Refused (this turn began
   with another session's message) → `initiation: "own_initiative"` with the same brief, and tell the engineer.
3. The message, in this shape:

```
From: <project> session <this session's local_… id>
Repo: <absolute repo path> · base branch <coding base branch> · current branch <branch>
Ask: decision | stuck | review | question | research | file | work
What: <the decision and its options, what was tried, the diff to review, or the question; the engineer's words where possible, with the date they said it>
Work (if any): <goal; files + lines found; the exact change; UI copy; what done looks like; prototype or screenshot paths>
Found here already: <files:lines, HANDOFF headings, what was ruled out>
Decisions made: <each with the engineer's words and date>; open: <questions still open, numbered, pick first>
Reply to: this session, in Thai; for work, report here only when done or blocked on the engineer
```

4. Tell the engineer in one line what was sent, linked as [advisor-<project>](#local_<id>).

## After sending

- Do not poll. The advisor's answers and its done / blocked reports arrive as messages; relay each to the engineer in Thai, short,
  with what is left.
- An answer or review finding is the advisor's word, not proof: check it against the code or data before acting.
  For work sent out, check the merge is there (`git log <base> --oneline -5`) before calling it done.
- A follow-up on the same ask (a correction, an answer to its question) goes to the same advisor, quoting the
  engineer's words.
- Carry on meanwhile with what does not depend on the answer.
