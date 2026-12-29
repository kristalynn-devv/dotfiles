## Review and tests

5. **Review by size, once, at the end**: small → read the diff yourself · ordinary → one separate reviewer · high-risk
   (hard to undo, auth/security, money, user data, migration, deleting data) → a separate reviewer, then the user · the
   reviewer gets only the requirement and the diff, and reports only bugs, security and gaps · after fixes check only the
   fixed spots; a second review only when a fix touches structure or other parts.
5a. **UI work larger than small, and all money work, goes once to a fresh tester subagent** (skill `tester`; no session of
   its own) before the user looks; it tests only what changed. Other small work: look at the changed screen yourself ·
   repeat each fault here before fixing it.
6. **Tests: narrow for every commit, the full set once, at "push" or before a PR**
   - Per commit: build, type-check, only the tests for what changed. Small pieces in a conversation: spot-check each.
   - **No check runs twice on the same code**: the builder runs type-check and its files' unit tests, no e2e, and reports
     commands + results; the main session reads those, then runs e2e once, for the changed screens, when the work is put
     together.
   - **A failing e2e**: rerun only that test; a passed one only when the fix touches what it covers; failed twice → find
     the cause from the screenshot, trace and log before running again.
   - Looking at a screen → the browser (`playwright-cli`), never a throwaway e2e spec.
   - A pure question: answer it, no workflow.
6a. **Work left uncommitted or unpushed, in the cases Git says to ask → ask once**, saying what commit and push would each
   do (files, branch, checks, other sessions' commits going up).
6b. **A new test earns its place**, builders too: it fails when the bug is planted · extend a test that already covers the
   thing · the smallest level that catches the bug; e2e only for main paths across several parts · no waiting on real time
   (fake timers; e2e waits for what shows) · a migration's one-time data checks go once it is on production; a rule still
   in force moves to an ordinary test first.
7. **Every progress update has a table of all summoned agents** (what, repo/worktree, status), including those a builder
   spawned; `ListAgents` first · mention other sessions in the same repos when it matters.
