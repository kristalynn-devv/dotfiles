---
name: "ask-advisor"
description: "From a project session, bring a question, a research ask, a review or a decision to file to the project's advisor session (~/WORK/advisor), which keeps the project's wiki and memory. Use when the engineer says to ask / consult the advisor (ถาม advisor, ปรึกษา advisor, /ask-advisor), when a question needs research or the project's past knowledge beyond this repo, when a high-risk diff wants a review against past decisions, and when a decision is worth keeping in the wiki. Not for sending work out: the main session does that (skill dispatch)."
---

# ask-advisor — the project session's line to the advisor

The workflow, set by the user 2026-12-10 ("ใช้แบบผสม แก้เลย"): the engineer talks to the project's main session,
which builds small work itself and sends medium to large work to worker sessions (skill `dispatch`). The advisor (its
own repo, `~/WORK/advisor`, skill `advisor`) keeps the project's wiki and memory: it answers, researches, files and
reviews; it sends no work.

## What goes to the advisor, what stays here

- **Stays here**: questions this repo answers (code, its HANDOFF, docs), and small work with every decision made
  (about 1–3 files, no migration, no money / security / user data, no design choice) — built here (`~/.claude/CLAUDE.md` › Working rules 10).
- **Stays here too**: medium to large work → this session slices it and starts worker sessions (skill `dispatch`).
- **Goes to the advisor**:
  - a question that needs research, or what the project knew or decided before (the wiki, past sessions);
  - a review of a high-risk diff against past decisions (dispatch §4);
  - a decision or finding worth keeping across sessions, to file in the wiki;
  - anything the engineer says to ask there.
- Before sending, search here first (`~/.claude/CLAUDE.md` › Working rules 2a) and put what was found in the message, so the advisor does
  not redo it.

## Sending

1. Find this project's advisor (one advisor session per project, the user 2026-12-10: "แยก session ต่อโปรเจค"):
   `<project>` = the `wiki` column of this repo's row in `~/WORK/advisor/projects.md` (no row → the repo folder name
   in kebab-case; the advisor adds the row). `mcp__ccd_session_mgmt__list_sessions` and look for a session titled
   `advisor-<project>` whose folder is `~/WORK/advisor` and which is not archived. Found → `SendMessage` with `to` =
   its `local_…` id. A session titled only `advisor` is not this project's advisor.
2. None → start it: `start_session` with `initiation: "user_asked"` (the engineer's word, or this skill's standing
   rule, sent it there), `context: "fresh"`, `cwd: "~/WORK/advisor"` (absolute path), `use_worktree: false`,
   `title: "advisor-<project>"`, `model` and `effort` unset (the advisor is a main session and keeps the user's pick,
   `~/.claude/CLAUDE.md` › Working rules 4h), the message below as its brief, prefixed with "Load skill advisor first; you are the advisor for <project>." Before the call: a bold
   title line and one sentence.
3. The message, in this shape:

```
From: <project> session <this session's local_… id, if known>
Repo: <absolute repo path> · branch <current branch>
Ask: question | research | review | file
What: <the question, or for review the branch + base and the brief, or for file the decision; the engineer's words
where possible, with the date they said it>
Found here already: <files:lines, HANDOFF headings, what was ruled out>
Decisions made: <each with the engineer's words and date>; open: <questions still open, numbered, pick first>
Reply to: this session, in Thai
```

4. Tell the engineer in one line what was sent and to which session, linked as [advisor-<project>](#local_<id>).

## After sending

- Do not poll. The advisor's reply arrives as a message or a side-session note.
- A reply is the advisor's report: its review findings are hypotheses until checked here against the code or data.
- A follow-up on the same ask goes to the same advisor session, not a new one.
- This session does not wait idle on an answer it can work around: carry on with what does not depend on it.
