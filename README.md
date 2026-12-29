# dotfiles — Claude Code instructions and skills

The single source of truth for the rule files and skills Claude Code reads.

## Layout

- `claude/` — the source files (edit here only) · `~/.claude/CLAUDE.md` is a symlink to `claude/CLAUDE.md`, and its
  `@import`s resolve from the real path in `claude/`
  - `CLAUDE.md` — the short core loaded every time (under 100 lines, since 2026-12-29); the full text of each rule is in
    skill `work-rules`; it ends with `@DB-ACCESS.md`
  - `rules/` — rules that load only when a matching file is touched (`paths:` header); `sync.sh` links them to `~/.claude/rules/`
  - `RULES-HISTORY.md` — the long form of the rules, with the full text from before the 2026-12-27 shortening (the why, the user's words, dates); not imported
  - `DB-ACCESS.md` — gitignored (internal hosts): the always-loaded core of the DB rules; the rest is the `db-access` skill
- `skills/` — Claude Code skills, one folder per skill (the folder name matches the `name:` in its `SKILL.md`) ·
  `sync.sh` links each one to `~/.claude/skills/<name>` · a real folder found at a link target is moved to `.backup/`,
  not deleted
  - `implement/` — the build rules for any code change (gathered from the retired leancode, 2026-11-28): plan and
    goal, proof per kind, build lean, verify, review on risk, audit, land, report; a small core with `references/` read
    at each step
  - `work-rules/` — the full text of the global rules, one reference file per subject, read when the core says so
  - `pause/` — `/pause`: save the context, where work stopped and any open decision to `HANDOFF.md`; also checkpoints;
    `trim_handoff.py` moves old sections of a note over 300 KB to `HANDOFF-archive.md`
  - `resume/` — `/resume`: find the note, check it against reality, settle the open decision, continue
  - `build-steps/` — which skill runs each build step and the proof it still owes, the plugin check and the fallbacks
    (loads only when a build step needs it)
  - `dispatch/` — the project's main session slices medium to large work, starts a worker session per slice, follows,
    checks and merges
  - `advisor/` — how the advisor works: a fresh read-only subagent per ask that reads the project's wiki in
    `~/WORK/advisor` and answers; the main session files the outcome
  - `ask-advisor/` — from a project session: start the advisor subagent for a hard decision, a stuck problem, a review or research
  - `tester/` — a fresh subagent that did not build the work: uses the running app and reports UX/UI and money faults before the user looks
  - `llm-wiki/` — Karpathy's LLM Wiki pattern; each project's wiki lives in `~/WORK/advisor/wiki/<project>/`
  - `feedback/` — run a batch of feedback to the end from the main session
  - `ui-rules/` — the UI and wording rules (Working rules 12–12f), loaded before a screen or its words change
  - `db-access/` — gitignored (internal hosts): the full DB rules and the DB map; copy it to a new machine by hand
  - `cursor-dispatch/` — the builder for larger work while Working rules 4g says so, or on request: hand a settled build slice to Cursor's agent CLI (`cursor-agent -p`)
    in its own git worktree, then verify the result in Claude · needs `cursor-agent` (`curl https://cursor.com/install -fsS | bash`)
    and `cursor-agent login` once
- `cursor/` — Cursor's side, linked only when `~/.cursor` exists · Cursor reads the skills from `~/.claude/skills`
  itself
  - `rules/global-rules.mdc` — an always-on user rule pointing Cursor at the same `~/.claude/*.md` rule files
  - `rules/session-commit.mdc` — code work proves itself; ask before commit; commits staged by path
  - `hooks.json` + `guard.sh` + `guard-patterns.txt` — `guard.sh cursor` on `beforeShellExecution`: blocks
    irreversible shell commands (moved out of leancode 2026-11-28)
  - `rules-review/` — weekly: what the user had to say again, whether a rule covers it, and one proposed line each
- `claude/hooks/` — called from `~/.claude/settings.json` (added by hand, `install.sh` prints the lines):
  `context-check.sh` (UserPromptSubmit) says when the context passes 300k tokens; `ui-look-check.py` (Stop) sends a turn back once when it ends on "not checked / not fixed yet" without a reason, and asks once for
  a look at changed screens before the turn ends
- `ORDER-TEMPLATE.md` — for the user: a short form to copy when giving a new or large task (Thai); not loaded by Claude
- `sync.sh` — links every `claude/*.md` and every `skills/<name>/` into `~/.claude/`, and `cursor/` into `~/.cursor/`
- `install.sh` — the whole setup in one command: `sync.sh`, then `node` (Homebrew), the plugins, `playwright-cli` and
  the `antd` MCP below installed or updated to their latest version, and `skillOverrides` merged into
  `~/.claude/settings.json` (a skill already listed there keeps its value); safe to re-run

## Usage

```bash
git clone https://github.com/kristalynn-devv/dotfiles.git ~/dotfiles && bash ~/dotfiles/install.sh
```

Everything is a symlink, so edits need no re-run. Run `install.sh` (or only `sync.sh`) again after adding a skill.

Keep one clone per machine, at `~/dotfiles`. The links point at the clone `sync.sh` ran from, so edits made in a second
clone are not live until they are pushed and that clone pulls them. To have the repo next to your other repos as well,
link that path instead of cloning again, after moving any old clone there aside:
`mkdir -p ~/Documents/GitHub && ln -s ~/dotfiles ~/Documents/GitHub/dotfiles`.

## Installing the skills

**Full setup** (your own machine): the Usage line above links every skill in `skills/` into `~/.claude/skills/`,
together with `CLAUDE.md` and the rule files, and installs the plugins.

**Skills only** (another machine, without this repo's `CLAUDE.md`):

```bash
git clone https://github.com/kristalynn-devv/dotfiles.git ~/dotfiles
mkdir -p ~/.claude/skills
for s in ~/dotfiles/skills/*/; do ln -sfn "${s%/}" ~/.claude/skills/"$(basename "$s")"; done
```

A real folder with the same name already in `~/.claude/skills/` (an old clone, say) has to be moved aside first;
`sync.sh` does that for you, the loop above does not.

**Windows:** run the above in WSL, or link each skill from an elevated Command Prompt:

```bat
mklink /D "%USERPROFILE%\.claude\skills\pause" C:\src\dotfiles\skills\pause
```

**After installing**

- Check: start Claude Code and type `/pause`, `/resume` or `/advisor`; if it is listed, it is installed.
- Update: `git -C ~/dotfiles pull`. The skills are symlinks, so edits arrive without re-running anything; re-run
  `install.sh` (or the loop) only when a new skill or plugin is added.

## What the build steps use

The `build-steps` skill (pointed at from `~/.claude/CLAUDE.md` › Workflow) hands some build steps to the skills below. Each one
is optional: a missing one is named with the command to install it, and the step is done by hand with its proof. `install.sh` installs all of them; the commands below are for doing it by hand.

| What | From | Install |
|---|---|---|
| `implement`, `dispatch`, `pause`, `resume`, `advisor`, `ask-advisor`, `tester`, `llm-wiki`, `feedback`, `build-steps`, `cursor-dispatch`, `ui-rules`, `rules-review` | `skills/` in this repo | `sync.sh` |
| `mattpocock-skills` (wayfinder, tdd, diagnosing-bugs, code-review, research, …) | plugin | `claude plugin marketplace add anthropics/claude-plugins-official` (a fresh machine may not have it yet), then `claude plugin install mattpocock-skills@claude-plugins-official` |
| `context7` (library docs) | plugin | `claude plugin install context7@claude-plugins-official` |
| `impeccable` (UI structure and checks) | plugin | `claude plugin marketplace add pbakaus/impeccable && claude plugin install impeccable@impeccable` |
| `daisyui` (on new projects, and where a project already uses it) | plugin | `claude plugin marketplace add saadeghi/daisyui && claude plugin install daisyui@daisyui` |
| `playwright-cli` (looking at the real app from Bash) | npm + skill | `npm install -g @playwright/cli@latest`, then `playwright-cli install --skills --global` |
| `antd` (Ant Design docs, demos and tokens, official) | npm + MCP | `npm install -g @ant-design/cli@latest`, then `claude mcp add --scope user antd -- antd mcp` |

Check with `claude plugin list`. Claude Code blocks destructive commands itself (auto mode `soft_deny`); Cursor gets `cursor/guard.sh`.

Two settings save tokens in every session. Add them to `~/.claude/settings.json` by hand, since Claude Code does not
let the agent edit its own settings; `install.sh` prints them at the end until they are there:

```json
"skillOverrides": {"dataviz": "name-only", "artifact-design": "name-only", "artifact-diagramming": "name-only", "artifact-capabilities": "name-only", "claude-api": "name-only"},
"syncClaudeAiSkills": false
```

`syncClaudeAiSkills: false` also stops older copies of `pause`, `resume` and the user's retired `wayfinder` uploaded to
claude.ai from loading beside the ones in use.

## Adding a rule

1. Rules that apply to every project go into the matching file of `skills/work-rules/references/`, with a line in `claude/CLAUDE.md`
   only when it is needed every time (merge or cut one there: under 100 lines), not in Claude auto-memory; the
   why goes into `claude/RULES-HISTORY.md`.
2. Anything with internal hosts or data goes into the gitignored `claude/DB-ACCESS.md` or a gitignored skill, never
   into `CLAUDE.md` (the remote is public).

## Adding a skill

1. Create `skills/<name>/SKILL.md` — `<name>` must match the `name:` in its frontmatter.
2. Run `sync.sh` once to link it into `~/.claude/skills/`. Later edits need no re-run: the folder is a symlink.
3. Add a line under "Layout" above.
