---
name: "ask-advisor"
description: "From the project's main session, ask the project's advisor (a fresh read-only subagent that reads the project's wiki in ~/WORK/advisor) only when needed: a decision that is hard to reverse (structure, schema, API), a problem not solved after two rounds, high-risk work (auth, money, migration, deleting data), a question the repo cannot answer, research, or a review; then file the outcome in the wiki. Use in those cases and when the engineer says to ask the advisor (ถาม advisor, ปรึกษา advisor, /ask-advisor). Not for ordinary build work: the main session builds it."
---

# ask-advisor: the main session's second opinion

`~/.claude/CLAUDE.md` › Working rules 4g. This session runs the build. The advisor is a subagent started here for one ask (the
user 2026-12-29: «เปลี่ยนเลย»); do not look for, start or message an `advisor-<project>` session.

## When

- **A decision that is hard to reverse**: structure, schema, API (Ask: decision).
- **A problem not solved after 2 rounds**: re-check the assumptions here first; still unclear → Ask: stuck, with the
  assumptions and what was tried.
- **High-risk work**: auth, money, migration, deleting data (Ask: review, or decision before starting).
- **A question this repo cannot answer**, or research (Ask: question, research).
- Not for ordinary build work. Search here first (Working rules 2a) and put what was found in the brief.
- Only something to file, nothing to ask → no advisor: file it here (skill `advisor` §3). Work the engineer says to send out →
  skill `dispatch`, here.

## Asking

1. `Agent`, `subagent_type: "general-purpose"`, no model override, in the background. One ask per subagent; asks that do not
   depend on each other may run at once.
2. The brief:

```
You are the advisor for <project>. Read ~/.claude/skills/advisor/SKILL.md first and follow it, limits included.
Repo: <absolute repo or worktree path> · base branch <branch> · current branch <branch>
Ask: decision | stuck | review | question | research
What: <the decision and its options, what was tried, the diff or plan to review, or the question; the engineer's words where possible, with the date they said it>
Found here already: <files:lines, HANDOFF headings, what was ruled out>
Decisions made: <each with the engineer's words and date>; open: <questions still open, numbered, pick first>
```

3. Tell the engineer in one line what was asked. Do not poll; carry on with what does not depend on the answer.

## After the answer

- It is the advisor's word, not proof: check it against the code or data before acting.
- A follow-up on the same ask goes to the same subagent (`SendMessage` to its id); a new ask gets a new one.
- Its questions for the user are asked here, with this session's own, in one list (Working rules 4i).
- **File the outcome** once it is settled, in this session, by skill `advisor` §3: no one else will. The pages it found out of
  date are corrected in the same go, checked against the project's row or doc first, without asking.
