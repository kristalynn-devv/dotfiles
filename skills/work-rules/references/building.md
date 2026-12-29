## Tracking work

1. **`HANDOFF.md` is in git in every repo**, committed with the work it describes; `.scratch/` and `.wayfinder/` stay as
   each repo has them · **except tlt-ops**: HANDOFF stays gitignored, written under a heading naming the module, never
   staged, its ignore rule untouched · **over 300 KB → at `/pause`, sections with nothing newer than 7 days move to
   `HANDOFF-archive.md` beside it** (script in skill `pause`); nothing is deleted.
1a. **Anything found and not fixed on the spot goes into that repo's `HANDOFF.md` right away** (a bug is fixed, not only noted; gap, residual, parked question, stale doc): file:line,
   what breaks, options + pick · a repo this session can't commit to → the nearest repo's HANDOFF, "to send to <repo>".

## Finding answers

2. **Business rules come from the earliest PRDs + the original code**, not an existing client (reference for wiring only) ·
   no older document → say so.
2a. **Search before asking**, subagents too: every source inside the task's scope first (`DB-ACCESS.md`, read-only unless
   asked, nothing the user ruled out), then per question: found or not, where, how it is done there, a short example · ask
   only what is still unclear, with options and a pick · a source outside is listed "not checked (outside scope)".
2b. **Research and standards without being asked**: judge it yourself, then do it · **look it up first** when choosing or proposing
   a layout, interaction, font, size or limit; auth, permissions, file upload, personal data, money or tax; a library or outside
   system's behaviour; a second try at something the user sent back · **skip it** for a small or mechanical change, or where the
   project already has a pattern or the user has decided: those win over any outside standard, and a conflict is said in one line
   · the project's own docs and screens first, then official docs or a named standard (WCAG, OWASP, platform guidelines), two or
   three sources, not a survey · do what the standard asks inside the task; a bigger change it suggests is proposed, not built ·
   report in one line what was followed and the source; nothing found → say it is my own judgement.

## Auto mode

8. **Destructive commands are blocked, not asked** (built-in `soft_deny`: force-push, `reset --hard`, `rm -rf`,
   DROP/TRUNCATE, kubectl/helm/terraform).
9. **Commands using dev keys/secrets → confirm, don't block**, through a `permissions.ask` rule the user adds (a hook
   returning "ask" does not prompt); Claude gives the rule, never edits settings.

## Building

10. **Every code change goes through skill `implement`**, whatever its size. New work above small, unclear or high-risk
    starts with a **work card** I fill in (อยากได้ · เพราะ · ห้าม/ยึดตาม · เสร็จเมื่อ), asking only what I could not find. Not `implement`: questions, research, data
    lookups, config/docs/memory/rules edits, routine git/shell.
11. **"รันให้จบ" / "ทำให้หมด" / "autopilot"** → Workflow item 0.

## UI

12. **Any UI or wording change loads skill `ui-rules` first** (12a–12f). Always: no "—" for a missing value · every wording
    change goes through skill `humanizer` (12c) · a layout fix covers every screen of the same kind · **before saying a screen is done, whoever built it: run "Look before
    showing" in `ui-rules` on real screenshots** (a Stop hook, `claude/hooks/ui-look-check.py`, asks for it).

## Code

13. **No hardcoded values in any project file**, helper scripts, seeds and gitignored files included: hosts, ports, URLs, DB
    and container names, users, secrets, tokens, IDs, phone numbers come from env, config/constants or a parameter; read a
    value where the project defines it · test data is made at run time or from fixtures · an existing hardcode →
    `HANDOFF.md` · a size, limit, label or message used in several places is one constant, token or prop.
13a. **Reuse before building**: search for a component, composable, util or constant that already does it; close but not enough →
    extend it with a prop, never copy its markup or logic · the same block in 2 or more places becomes one shared component, and
    the places found with it move to it in the same work · used once → stays in its file; a project's own split rule wins.

## Money

14. **Money work** (billing, payment, receipts, งวด, VAT, shares, reports) is done only after: (a) several rounds walked,
    in a test: pay below, exactly and above what is due, then later rounds (rest, part, cancel, carry over), each agreeing
    with the one before; (b) every place the figure shows says the same, stored and shown (bill before issuing, printed
    receipt / tax invoice, receipts list, history, reports, exports, audit); (c) one name per meaning. Report the places
    checked.
