# Review and Optimize: §4, Optimize
Read before the §4 round (Full tier: ordinary and high-risk work), and before Optimize on any change above the typo tier.

## 4. Review — delegated, once, when the work ends

Review deliberately, not repeatedly. One pass by a reader that didn't write the code beats several re-reads by the model that just wrote it — that model is the worst reviewer of its own work.

- **When it runs** (`~/.claude/CLAUDE.md` › Working rules 5; the user 2026-12-15). Small (Typo and Small tiers): no reviewer; read the diff yourself. Ordinary (Full tier): one separate reviewer, once, when the work ends, before push / PR. High-risk (hard to undo, auth/security, money, user data, migration, deleting data): a separate reviewer, then the user looks at it too; small pieces of high-risk work are reviewed at once, not saved for the end. Pieces asked for during a conversation are not reviewed one by one: one round covers them before push / PR or when the user says it is done. §8 says what was and was not reviewed.

- **Delegate it** — §5 owns the mechanics of spawning, briefing, and the spawning-forbidden fallback, and its standing authorization covers this round. A missing "use a subagent" in the current message is not a ban. Spawn a general-purpose agent (the `Agent` tool with `subagent_type: "general-purpose"`). It runs in the background, so draft the §8 report and walk §7's lines up to §3 while the round runs — neither edits the diff, and the rest of §7 waits for what comes after. Optimize and any fix wait for the findings. **The reviewer reads and reports; it never edits.** Fixing is the main session's job — a reviewer that patches its own findings puts changes into the diff that nobody reviewed, and collides with §5.
- **Brief it with the requirement and the diff only** — the requirement (the user's words, or the story / ticket text) and the full diff (`git diff`, plus `--staged`). No session history, no list of files to read: it may open files the diff touches to check a finding. Ask for concrete findings — file, line, what breaks — not a grade.
- **It reports only three kinds of finding:**
  - *Bugs* — wrong behaviour, edge cases, empty/null inputs, error paths, async ordering, a request/response shape that does not match across the stack.
  - *Security* — auth checks, input trust, data exposure.
  - *Gaps against the requirement* — what was asked and is missing or different.
  No style, naming or tidy-up findings; Optimize covers those, in this session.
- **Ask what should be there and isn't.** A diff can only show what was written; these get missed precisely because nobody typed them — rate limiting or lockout on anything guessable, an authorization check on a path that just became reachable, an upper bound on payload size and page size, a timeout and a retry cap on every outbound call. A new surface usually needs a control no one wrote.
- **Findings are evidence, not verdicts.** The reviewer lacks this session's context and will sometimes be wrong. Check each finding against the code before acting on it, and name the ones you rejected and why. "Fixing" a finding you don't believe makes the code worse and buries the findings that were real.
- Fix what it finds, then check only the fixed spots (their narrow tests). A second round only when a fix touches structure or other parts of the code; otherwise one round is the whole loop.
- **Two rounds is a hard ceiling, not a budget to spend.** Hitting it is a signal, not a step: stop delegating, say plainly that the change has outgrown one review cycle, and hand the caller (§0) the findings that are still open plus what you'd do next. Re-reviewing past the ceiling hides a scope problem instead of surfacing it.
- A clean pass means the process is clean, not that the goal is met. Before moving on, confirm the one-sentence goal from §1 is actually satisfied, not just that no more issues turned up. Then run the Structure check on the diff, then Optimize — a correct diff the caller still has to clean is not done.

## Tester — UX/UI and money work

`~/.claude/CLAUDE.md` › Working rules 5a. The reviewer reads the diff; the tester uses the app. Run it once, after the
review's fixes and Optimize, before the user is asked to look. One text or colour fix in one spot gets no tester: look
at it yourself.

- **Spawn** one `Agent`, `subagent_type: "general-purpose"`, no model override, never the builder. Several testers only
  for parts that share no data or screen.
- **Brief**: the requirement in the user's words, how to open the app (URL, start command, where the project's seed keeps
  the test login), the screens touched and their sister screens, the prototype if there is one. Leave out how it was
  built and what you think is right.
- **Limits**: local app and local docker data only; it may create test data there. It edits no code, commits nothing,
  runs no test suite. Screenshots go to the scratchpad; it returns only the paths that show a fault.
- **UX/UI, it checks**: every state (empty, loading, error, long text, many rows, disabled) at phone, tablet and desktop
  width; buttons the same size and on one row (12e); the same word for the same thing on every screen; the main task from
  start to end: number of steps, whether each action says what happened, whether an error says how to fix it, going back
  without losing input, touch and keyboard; the prototype, side by side.
- **Money, it checks**: item 14's rounds (below, exact, above, the rest, cancel, carry over) and that every place showing
  the figure agrees.
- **It reports** per fault: screen, steps to repeat, expected and seen, screenshot path; then what it checked and what it
  could not. A matter of taste is marked as one.
- **Then**: repeat each fault yourself before acting on it and drop what does not happen. Fixes go to the builder, and
  only the fixed spots are checked again. §8 names what the tester covered, or says it could not run and why.

## Optimize — one pass, then stop

§4 asks what breaks. This asks what the caller will still want to delete once the change is correct. A finding §4 already fixed is not done again here.

Run it on the diff you are about to hand over, after §4 when that round ran, and after §3 has been re-run for any fix that landed. The session that holds the goal runs it — it edits, so it is not delegated and it is not a second review. The typo tier skips it. A small-tier change runs it only on the lines it touched.

Three moves, in order:

1. **Remove.** Dead code, unused names, debug leftovers, a branch the final shape made unreachable, a comment that restates the next line. If removing it does not change behavior, it goes. Orphans this change created go; pre-existing dead code stays and is named in §8.
2. **Collapse.** A helper, parameter, or branch this change added that now has a single call site and no reason to vary. Inline it. A seam Structure named as load-bearing stays, including when it has one call site. Do not add an abstraction, a config key, or a layer to make the diff cleaner.
3. **Bound the cost this change introduced.** An N+1, an unbounded loop or payload, a query or render that now runs per item with no cap. Fix those in place. A cache, an index, a pool, or a new dependency needs a measurement named in the §8 report. No measurement, no speed rewrite.

Out of scope: behavior the goal didn't ask for, files the task list doesn't name, and anything that changes what the tests assert. A move that would need a new or changed test is skipped and named in §8. It does not go back to §3 — going back reopens the walk, and §4 would run this pass again.

After the three moves, re-read the diff and re-run the check §3 already used. A pass that made no move re-runs nothing (§3). Green means the pass kept behavior. Red means revert the move that broke it — do not patch forward. An orphan the pass itself just created (an import left behind by a removal) is still this pass. Then stop. One pass is the whole budget. Anything you still see and did not do is named in §8 — it is not a reason to walk the diff again, and not a question for the caller.
