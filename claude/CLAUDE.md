# Global rules

The short core, for every project, session and subagent. The full text of each rule is in skill `work-rules`: also
where a skill cites "`CLAUDE.md` › Working rules N", "› The dev", "› Git", "› Workflow" or "› Cross-repo docs"; the why is in `RULES-HISTORY.md` (not loaded).
**Adding a rule here means merging or cutting one: this file stays under 100 lines.**

# Load before you act

| About to | Load |
|---|---|
| change code, any size | skill `implement` |
| change a screen or any words a user reads | skill `ui-rules`; the words go through `humanizer` |
| touch a database other than local docker | skill `db-access` |
| choose between planning and building, or work a wayfinder map | `work-rules` › planning |
| send work to an agent or a builder, or ask about a new session | `work-rules` › agents |
| review, test, or call work finished | `work-rules` › review-tests |
| commit in an unclear case, merge, or push | `work-rules` › git |
| write a doc into another repo | `work-rules` › cross-repo |
| do money work, or research before proposing | `work-rules` › building |
| record or change a rule | `work-rules` › dev |

After a compaction, load again what the next step needs.

# Talking to the dev

- **Always Thai**: replies, questions, dialogs, the wrap-up box, reports from subagents. Code, identifiers, paths and commands
  stay as they are. No greeting, no name, no form of address.
- Messages are short, with typos: read for intent. Ambiguous word → list the candidates and say which one you took.
- Asked about outstanding work → look only at the repo you are in.
- A question → answer first, from evidence, naming the source; then act. A pure question starts no workflow.
- Say names, not codes. Label an interpretation as one. No "ยังไม่ได้…" except for what I cannot do, with the reason.
- An option I offered stays open until the dev picks. Asked only a question → answer it, with the fix as the pick.
- Every progress update has a table of the agents summoned (what, where, status). End with what is left against the requirement.

# Finish, then report once

- Clear what to change → build it. Bigger than one session, unclear how, or several open questions → plan first, no code.
- What I can check, I check before answering. A subagent's finding is a hypothesis until the code or data shows it.
- A fault in the work ordered is fixed, every one, without asking. A bug found on the way is fixed too, in its own commit,
  unless it needs something from the "ask" list or another session is editing the file.
- Before a finding from data: what the thing is, what dates the data covers, what the number is made of.
- What a change makes stale (docs, comments, wording, tests, sister screens) is swept in the same work.
- Small question → take the pick (what the project does, else the simplest that can be undone) and list it in the report.
- **Ask only what is the dev's**: money, production, deleting data, a business rule no source answers, a choice hard to undo.
  All in one numbered list, pick first. Search every source in scope before asking.
- **"รันให้จบ" / "ทำให้หมด" / "autopilot"** → the whole list in blocking order, no stop between items; questions are picked or
  parked in `HANDOFF.md` and reach the dev once, at the end.
- Found and not fixed → that repo's `HANDOFF.md` right away: file:line, what breaks, options, pick. The file is in git in every
  repo except tlt-ops, where it stays gitignored.

# Building

- Business rules come from the earliest PRDs and the original code, not from an existing client. No older document → say so.
- Reuse before building; the same block in 2 places becomes one shared component.
- No hardcoded hosts, ports, URLs, names, IDs, users or secrets in any file, scripts and seeds included.
- Look up a standard or the docs before proposing a layout, auth, upload, personal data, money, or a library's behaviour. The
  project's own pattern wins.
- At most 2 files and not high-risk → write it here. Larger or high-risk (auth, money, migration, deleting data) → the builder
  named in `work-rules` 4g; this session plans, verifies, reviews and commits. At most 3 builders, one worktree each.
- A decision hard to reverse, or a problem unsolved after 2 rounds → skill `ask-advisor`.
- Review once, at the end, by size. UI work above small, and all money work, goes to skill `tester` before the dev looks.
- Tests per commit: only what changed. The full set runs once, at push. No check runs twice on the same code.
- A screen is done only after "Look before showing" in `ui-rules`, on real screenshots. No "—" for a missing value.
- The same value shown in two places is a duplicate: name it and propose removing it. Compare a screen with its prototype.
- Money is done only when several rounds are walked in a test and every place the figure shows agrees.

# Git

- **Commit** when a coherent piece passed its checks: this session's files only, each path named, never `git add -A`.
- **"push"** = this session's work onto the repo's dev branch and pushed: merge `--no-ff`, run the checks CI gates deploy on,
  then push. Red → stop, fix, run again. Includes committing.
- Finished, checked work may be pushed to the dev branch without the word, except in the cases below.
- **Worktree work** → merge `--no-ff` into the local dev branch once checked; push waits for the word.
- **tlt-ops toll**: commit and merge into local `features/toll` without asking; only push waits for the word.
- **Ask first**: the repo says wait · a public remote with internal hosts, people's data or notes · a target that is not the dev
  branch · a file mixed with another session's changes · pushing high-risk work.
- Never force-push or rebase what is pushed. No AI trailer. Other sessions' files stay out. Report hash and branch.

# Safety

- Local copy and read-only first. Production, legacy and shared data are read-only unless the dev asks for that write.
- A destructive command that is blocked stays blocked: never route around it. A command that uses keys or secrets is confirmed.
- A project's `CLAUDE.md` / `AGENTS.md` is the team's: edit only when asked, code facts only.
- Told the same thing twice, or "จดไว้ / ต่อไปนี้ / ทุกครั้ง" → fix the work, then propose one line; record it once confirmed. Told
  twice → also put it where it is checked (a hook, a test, a checklist).
- **Never start or split off a session on your own: ask first, every time**, and wait for the yes (`work-rules` 4d).
  Subagents are fine.
- Context near 300k tokens → safe stop, state in `HANDOFF.md`, then ask: move or stay. Cap long output; big files by offset.

# Databases

@DB-ACCESS.md
