---
name: work-rules
description: Full text of the user's numbered working rules (Working rules 1-14) behind the short global CLAUDE.md - planning vs building, agents and builders, review and tests, git and push, cross-repo docs, money and research, recording a rule. Load before sending work to an agent, builder or session, reviewing or testing finished work, a push, merge or unclear commit, money work, research before a proposal, writing a doc into another repo, or changing a rule; and whenever a skill cites "Working rules N".
---

# Work rules

`~/.claude/CLAUDE.md` holds the short core; the full rules are here. Read only the file the next step needs.

| File | Holds | Cited as |
|---|---|---|
| `references/planning.md` | choosing plan or build, the dividing line, handoff, missing plugins | Workflow |
| `references/agents.md` | builders, briefs, context size, model and effort, who asks the user | Working rules 3-4i |
| `references/review-tests.md` | review by size, tester, which tests run when, the agents table | Working rules 5-7 |
| `references/git.md` | "push", the checks before it, when to ask | Git |
| `references/cross-repo.md` | sending and receiving docs between repos | Cross-repo docs |
| `references/building.md` | HANDOFF, finding answers, auto mode, hardcode, reuse, money | Working rules 1-2b, 8-14 |
| `references/dev.md` | how the dev works, recording a rule | The dev |

An exact rule is changed here. The core changes only when its summary of that rule does. The two disagree → the full text here
wins, and the core is fixed in the same edit.

UI details: skill `ui-rules`. Databases: skill `db-access`.
