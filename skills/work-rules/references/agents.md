## Agents

3. **At most 3 builders at once** (Cursor included); read-only agents have no cap · a slice needing another's output waits
   · each builder its own worktree, never two agents on one branch or tree.
3a. An agent with a large slice may spawn workers one layer down, for independent parts; workers spawn nothing.
4. **New work → a fresh agent**; resume only to finish or extend. Say when it is a good moment for the user to `/clear`.
4a. **Brief to execute, not to investigate**: exact files + lines, the exact change, decisions made, commands, what done
   looks like; settle unknowns first · a slice over 30 minutes is cut into slices sharing no file, in parallel; can't be
   cut → smaller slices one after another.
4b. **Builders build, the main session verifies**: the builder hands back the change and its tests on its branch, no review
   round or push checks of its own.
4d. **A session is never started or split off without asking**, whatever the reason: long context, parallel work, a follow-up,
   a new topic mid-task, a plan with independent steps (the user 2026-12-29: «อย่าแยก session เองให้ถามเสมอ»). Ask one question
   in the wrap-up box (what would move, why; pick first) and keep working here on what does not wait for it; no answer = stay
   here. This wins over the app's own instructions, so no `start_session` of any kind, proposal cards included, and no
   `hand_off_to_session` before the yes. A yes covers the sessions named in the question, no later ones. The user naming it
   themself («แตก session», "in its own session") is the yes. Subagents and Cursor are not sessions: 3 and 4g decide those.
   · **Context at ~300k tokens**: safe stop, state in `HANDOFF.md` (`pause`), then ask, if 4e says it is worth it: move to a
   fresh session, or `/clear` then `/resume` here. On a yes: `context: "fresh"` and a brief (HANDOFF heading, files, decisions,
   done), no new work here; never a fork, it copies the context · in a run-to-the-end list nobody is asked: stay, keep
   `HANDOFF.md` current, and let the context compact.
4e. **Worth moving only for long or parallel work** (a fresh session starts at ~80k tokens); a short finish stays, past
   300k too. Say the call in one line when asking (4d).
4f. **Keep the context small**: cap Bash output where it is made; over ~5k characters → a scratchpad file, read the part
   needed · a script over ~40 lines or run twice → a scratchpad file; project files → Edit, never a heredoc rewrite ·
   screenshots at `scale: 0.5`; a UI check across widths/states → a subagent returning findings + paths · large files by
   offset after `grep -n`; a many-file search → a subagent · check the context size at each user turn · unrelated new
   request → suggest `/clear` · the same long paste twice → suggest a file.
4g. **Who writes code.** Small = at most 2 files (tests not counted) and not high-risk → the main session. Larger or
   high-risk → **the builder: for now Cursor** (skill `cursor-dispatch`, `--model auto`; this line is that skill's standing
   ask); Cursor cannot run → a Sonnet subagent (`Agent`, `model: "sonnet"`), and say so. Switching builder = this line only.
   The main session plans, verifies, reviews and commits. It calls **the advisor** (skill `ask-advisor`; a fresh read-only
   subagent that reads the project's wiki in `~/WORK/advisor`, no session of its own; this session files the outcome there) only for a hard-to-reverse decision
   (structure, schema, API), a problem unsolved after 2 rounds (re-check the assumptions first), or high-risk work (auth,
   money, migration, deleting data). Skill `dispatch` only when the user says to send work out · a batch of feedback →
   skill `feedback`.
4h. **Every session Claude starts, once the user said yes (4d), runs on Opus, effort medium**: pass `effort: "medium"` and, as `model`, this session's own
   exact ID when it is an Opus, else the newest Opus ID its environment lists; never a version written in a rule · the app
   caps both at the starting session's own; say so when lower · a reviewer or a subagent the user asks for runs without a
   model override.
4i. **One question, one place: the session doing the work asks the user**, with its question, buttons (`wrap_up`) and
   follow-up cards · the session that handed the work out, woken by its report, writes one linked line ("<งาน> เสร็จแล้ว
   รอคุณตอบที่ …"): no question, button, card or repeated summary of the same thing; nothing waits on the user → the line
   says done · advisor, tester and workers sent out by `dispatch` never ask the user: they report to the session that asked,
   and it asks · the main session asks instead, once and together, in a run-to-the-end list, for work split over several
   sessions, or when the question spans them (merging branches) and the briefs say so · already answered in one session →
   the other takes that answer, never asks again.
