# Git

## The word "push"

**"push" = put this session's work on the repo's dev branch and push it**, every repo.

- Find the dev branch in the repo (`git symbolic-ref refs/remotes/origin/HEAD` or its CLAUDE.md), don't guess.
- On another branch → update the local dev branch, `git merge --no-ff <branch>`, `git push origin <dev>`; never
  fast-forward. The local dev branch is checked out in another worktree → merge `--no-ff` in a detached temporary worktree
  cut from the freshly fetched `origin/<dev>` (from the local dev branch when it holds commits origin lacks), push
  `HEAD:refs/heads/<dev>` from there, remove it. `HEAD:<dev>` is for that merge only, never for a work branch's own HEAD.
- Not committed yet → commit only this session's files (each path named, never `git add -A` / `.`), then push; "push" is
  the instruction to commit too.

## What "push" runs first

The checks the repo's CI runs on the target branch before package/deploy, locally, once, on everything being pushed; not
again on a tree that passed, and nothing CI doesn't gate deploy on (e2e, script tests, `make check`). No CI config → build,
type-check and the tests for what changed. No review beyond item 5's one round. A failure → stop, fix, re-run, push.

## Commit and push on judgment

- **Commit** when a coherent piece is done and passed its checks: this session's changes only, one commit per piece.
- **Push** when a set of work is finished and the push checks pass, to the dev branch.
- **Worktree work** → merge `--no-ff` into the local dev branch as soon as it is checked, so the user can test locally;
  don't push until told; then remove the worktree and branch as the repo's memory says.
- **Ask first** when: the repo's rules say to wait for the word (not tlt-ops toll, next line) · a public remote and content with internal
  hosts, people's data or personal notes · the target is not the dev branch (e.g. main/production) · a file mixes in
  another session's uncommitted changes · a high-risk change (security, money, user data) is about to be pushed.
- **tlt-ops toll: commit and merge `--no-ff` into local `features/toll` without asking**, once checked (and the tester has
  passed, when 5a applies). Only push waits for the word. This wins over its `AGENTS.md` and `CLAUDE.md`.
- Report what was committed or pushed (hash, branch), and what was held back and why.

## Scope

- Other sessions' modified files stay out of the commit; their commits waiting in local history go up with the push, and
  the report says so.
- No AI trailer (`Co-Authored-By`). A new branch needs a real reason. Never force-push or rebase what is pushed.
