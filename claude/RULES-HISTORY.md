# Working rules — long form (history, the user's words, measurements)

Not loaded into sessions. The Working rules section of `CLAUDE.md` holds the rules themselves (`WORKING-RULES.md` until 2026-11-28, when the rule files were merged into `CLAUDE.md`; names below are as they were); this is the full text as of 2026-11-13,
kept as the record of why each rule exists. Add the why of a new rule here, and only the rule there.


These apply to every project, every session, every subagent — not tied to any one task.
Moved out of the Claude auto-memory of workspace `~/Documents/GitLab` on 2026-09-29
(the `--no-ff` merge rule is in `GIT.md` · GitLab/CI facts are in `~/Documents/GitLab/CLAUDE.md` §Environments)

## Tracking work

1. **`HANDOFF.md` is in git in every repo** — it is the team's work tracker. Never gitignore it; commit it with the
   work it describes · a repo that ignores it → remove the rule · on "push", HANDOFF.md edits made by this session
   count as this session's files · `.scratch/` and `.wayfinder/` are not covered; leave them as each repo has them —
   the user: "let handoff go into git, it's there for tracking work" · **exception: tlt-ops** keeps `HANDOFF.md`
   gitignored (commit 2f78fa2): several people work there and a tracked file would conflict; write to the local file
   under a heading naming the module, never stage it, never touch its ignore rule — the user, 2026-10-25
1a. **Anything found goes into that repo's `HANDOFF.md` right away** — a new gap, a residual, a parked question, a
   stale doc: write it (file:line, what breaks, options + pick) into the HANDOFF of the repo it lives in, on the
   branch carrying the work, not only into a run note or the chat · a finding in a repo this session can't commit to
   (other session's uncommitted HANDOFF, no clone) → record it in the nearest repo's HANDOFF as "to send to <repo>" —
   the user (2026-09-30): "whatever you find, keep it in that repo's handoff"

## Finding answers

2. **Business rules come from the earliest PRDs + the original code, not from an existing client** — for what a
   feature is supposed to allow, trace the oldest PRD/spec first, then the first commits / legacy snapshot · a client
   (web/app) is a reference only for wiring (which API, which screen) when porting between clients · no document
   older than the current one → say so plainly —
   the user: "web isn't the reference, look at how the early PRDs had it"
2a. **Search before asking — whatever raises the question** (a skill's interview or grilling step, a subagent's open
   question, a plugin's prompt, or my own) — before it reaches the user, search every source inside the frame for the
   answer, then show per question: found or not · where (file:line, doc section, table + query, earlier decision or
   memory) · how it is done there · a short example. Ask only what is still unclear after that, each with the options
   and a pick · the frame is what is already set: the task's scope (named project/repo/module), `DB-ACCESS.md` (which
   databases, in which order), read-only unless asked, nothing the user ruled out · a source outside the
   frame is listed as "not checked (outside scope)", never visited · a subagent runs the same search before it hands a
   question back — the user (2026-10-31): "ถ้าจะตั้งคำถามมาจากไหนก็ตามเช่น skill agents หรือ plugin ต่างๆ
   อยากให้ค้นหาให้ครบก่อนแล้วแสดงผลลัพธ์ว่าเจอไหมที่ไหนทำแบบไหนยกตัวอย่าง ถ้าข้อไหนไม่ชัดเจนก็ค่อยถาม
   แต่การค้นหาต้องอยู่ในกรอบที่ตั้งไว้"

## Agents

3. **No cap on parallel agents** (overrides leancode's `parallel.max_agents` = 3) — only the cap is lifted; the split
   rules stay: a slice that needs another slice's output waits · one owner per repo/worktree · never two agents on the
   same branch/tree · each builder gets its own worktree — the user: "call as many agents as you want"
3a. **An agent holding a large slice may spawn workers one layer down** — only when the parts of its slice don't
   depend on each other · the split rules of item 3 hold at every layer · workers are briefed to execute (item 4a) and
   spawn nothing further · the agent hands its workers' output back as its own slice, and the main session still
   verifies (item 4b) — the user (2026-10-14): "I want agents to split into subs in several layers so the work goes
   faster"
4. **New, non-continuous work → always a fresh agent**, never a resumed one · resume only to finish or directly extend
   what it was doing · a fresh agent gets a compact brief (repo, worktree, branch, contracts, queue) · the main session
   is the same, but only the user can `/clear` — say when it's a good moment for a clean break —
   the user: "when it's new work that doesn't continue from before, clear the session every time"
4a. **Brief a subagent to execute, not to investigate** — the main session does the finding first, then hands over
   everything: exact files + lines, the exact change for each item, decisions already made (callers checked, picks
   locked), commands to run, what done looks like · the subagent must not have to work out *what* to do or *where* ·
   anything still unknown → settle it before briefing (or brief a separate read-only research agent first), don't
   hand the builder a "find out whether…" — the user (2026-09-30): "when handing work to a sub agent, specify
   everything so it goes to do the work, not so the subagents go looking for it themselves"
4b. **Builders build, the main session verifies** — a builder subagent writes the change (and the tests for it),
   commits on its own branch, and hands back; it does not spawn a review round or run the full suite itself · the main
   session runs the tests and the review (items 5–6) on what comes back — the user (2026-09-30): "when a subagent
   finishes, it doesn't review/test itself, send it back to the main one"
4c. **Removed 2026-11-17: no per-task model or effort; every subagent runs on the main model at its usual effort.**
   The user, after the kt-labor comparison below: "งั้นลบกฏแยก model". A real-repo build (เบอร์ติดต่อกลับ on a cancel
   request, same brief, own worktrees): sonnet at low 44.8 s and opus 176.1 s, both passed `test:api` / `test:web`;
   opus followed the repo's conventions (`feat:` subject, HANDOFF entry, a Go unit test, one shared phone rule,
   field-level error) and sonnet did not. Real builds on this machine take 1–4 hours (leancode `FRICTION.md`), so the
   seconds saved were small next to the fix-ups; the 5-hour quota was hit twice in four weeks (2026-11-02, 11-11).
   What came before, the same day:
   **Lookups on the small model, building on the mid one, the rest on the main one** (2026-11-17) — builders on
   `sonnet` after a same-day benchmark, the user: "build ใช้ sonnet". Two build tasks, one run each, four models in
   parallel, graded by hidden tests. Small task (`parse_duration`): all passed 29/29, 18–25 s each. Larger task (an
   installment contract with month-end dates, pay/reverse and half-up late fees): all passed 31/31; sonnet 25 s,
   opus 40 s, haiku 47 s (most retries), fable 49 s. A review task with 4 planted bugs: opus, sonnet and fable found
   4/4 and haiku 3/4, missing the VAT truncation, so review stays on the main model.
   Effort, same tasks, one run each: sonnet build at low 17.6 s, usual 25.4 s, high 35.1 s, all 31/31 (high wrote
   more tests of its own) · opus review at low 12.3 s, usual 21.1 s, high 21.0 s, all found the 4 planted bugs, but
   low's VAT reasoning contradicted itself. The user, asked whether builders run at low: "เร็ว ถูกต้อง" → builders
   at `low`, review left at the usual effort.
   Earlier the same day the three-tier rule below and its hook `claude/hooks/require-agent-model.py` were removed, the user: "เอากฏตอน build ตอน review ออกว่าใช้
   model ไหน" · "เพราะตอน build ช้ามาก"; asked whether to split at all, the user picked the light form: "คืนแบบเบา" (lookups on `haiku`,
   builders on the main model; changed by the benchmark above) · why keep the lookup split: without any rule every subagent inherits the main model (210 of 215 on Opus, see below) · why drop the
   rest: the hook blocked spawns (leancode `FRICTION.md`, 2026-11-09, twice) and picking among three tiers on every
   spawn cost more than it saved for build and review. The rule as it stood until 2026-11-17:
   **Every spawn names its model tier; the top tier only where judgment is the job** — pass a model on every spawn
   (or set it in the agent's definition), never let it inherit by default · **light**: pure lookups — find a file, grep
   a name, read a page, collect facts with sources · **mid**: building from a full brief (item 4a), mechanical edits,
   test writing, broad searches, summaries · **top**: review (item 5), diagnosing a bug that didn't yield, planning or
   research that has to weigh options, anything high-risk (security, money, user data) · not sure → mid ·
   **which model a tier is**: Claude Code on Anthropic's models → `haiku` / `sonnet` / `opus` · Claude Code on another
   provider (Bedrock, Vertex, a gateway, or a non-Claude model behind `ANTHROPIC_BASE_URL`) → still pass `haiku` /
   `sonnet` / `opus`: they resolve through `ANTHROPIC_DEFAULT_HAIKU_MODEL` / `ANTHROPIC_DEFAULT_SONNET_MODEL` /
   `ANTHROPIC_DEFAULT_OPUS_MODEL`, which have to name that provider's small / mid / top model — unset, the alias asks
   the provider for a Claude model it may not serve, so check them before the first spawn and give the user the three
   lines to add when they are missing · another harness (Codex, Cursor, Gemini CLI, …) → its own small / mid / top
   model through its own model option · one model only, or no per-agent model choice → spawn without one and say so
   once; the tier still decides whether the work is worth a subagent · a fork always runs on the main model; spawn a
   fresh agent on a lower tier instead when the work doesn't need this conversation · this is the user naming the model
   for `leancode`'s spawn rule · enforced in Claude Code by `claude/hooks/require-agent-model.py` · why: 30 days of
   this machine's logs (2026-10-02 → 11-01) had 210 of 215 subagents on Opus because none named a model — about 515k
   input-equivalent tokens each, 17% of all spend — the user (2026-11-01): "ทำเลย", to the proposal that search and
   spec-driven agents run on Sonnet in every project · tiers instead of Claude names, the user (2026-11-05): "แก้ไข
   การแยก model ทำงาน ในกรณีที่ไม่ใช่ claude ด้วย"
4d. **Context at ~500k tokens → move to a new session** — every project · once this session's context reaches about
   500k tokens: bring the current step to a safe stop (finished, or parked), write where it stands to the repo's
   `HANDOFF.md` (`pause`), then **fork into a nested session myself** (a session under this one, made with the
   harness's fork / hand-off, carrying the remaining plan and the HANDOFF heading) and stop starting new work in this
   one · plain CLI (the model can't start a session there; a forked subagent reports back into this one, so it is
   not one) → ask the user to run `/branch` (copies this conversation into a new session, the old one stays for
   `/resume`), or `/fork` when agent view is on, with the HANDOFF heading to continue from · in autopilot, finish the
   ticket in hand first, then fork into the nested session · first check it is worth it (item 4e) — the user
   (2026-11-05): "เมื่อ context 500k แล้วให้ สร้าง session ใหม่ทุกโปรเจค" · (2026-11-06): "ครบ 500k context ให้แยก
   branch ออกไป session ใหม่" — "หมายถึงให้ fork ออกไปอีก session" ·
   "ใช้คำว่า nested ดีกว่า"
4e. **Before any fork into a nested session, check it is worth it** — every project, every fork (the 500k move of
   item 4d, a task split off, a parallel step) · a nested session starts at about 80k tokens of context before it
   does anything (the user's figure), so the work it takes over has to be worth more than that · worth it: the work
   left is long (many steps or tickets, or more than this session's room), or it runs on its own in parallel while
   this one goes on · not worth it: what is left is a handful of tool calls, a single edit, or a short finish that
   fits in this session's room → finish here (past 500k too, when the finish is that short) · say the call in one
   line: work left, roughly how much it needs, fork or stay — the user (2026-11-06): "ก่อนจะแยก fork ออกไปเช็คก่อนว่า
   คุ้มไหมเพราะแยกออกไปต้องใช้ context เริ่มต้นประมาณ 80k"
4f. **Keep what enters the context small** — every project, every session and subagent · everything a tool call
   sends or returns stays in the context until the session ends or compacts, so:
   (a) **Bash output**: cap it where it is made — `| tail -n 40`, `| head`, `grep -c`, `--quiet`, a test runner's
   failures-only mode · output that may run past ~5k characters → redirect it to a scratchpad file and read only the
   part needed (`grep`, `tail`, Read with offset/limit) ·
   (b) **no long code inline in a command**: a script over ~40 lines, or one run more than once → Write it to the
   scratchpad once and run it by path; a change to a project file → Edit the exact spot, never a heredoc or
   `python - <<` rewrite of the file ·
   (c) **screenshots**: `scale: 0.5` unless the detail needs full size · take and Read only the images the check
   needs · a UI check across several widths or states → a subagent that looks at the images and
   hands back findings plus the paths of the images that show a problem ·
   (d) **reading**: Read a large file by offset/limit, after `grep -n` finds the place · a search across many files
   → a subagent that returns the conclusion, not the file contents ·
   (e) **item 4d is checked, not assumed**: look at the context size at the start of every user turn; past ~500k,
   item 4d applies before new work starts · a request that builds on nothing in this session → say it is a good
   moment for `/clear` (item 4) before starting it ·
   (f) **long material from the user**: when the user pastes the same long text (a log, a spec, a table) more than
   once, suggest keeping it as a file and passing its path —
   why: 25 sessions of 2026-10-26 → 11-09 measured from the transcripts: sessions ran to 966k tokens with 6–10
   compactions; Bash commands ~16% of message content (69% of it heredoc scripts, up to 33k characters each), Bash
   output ~17% (a third from results of 5–20k characters), Read screenshots ~11% (up to 870 images in one session) —
   the user (2026-11-09): "ร่างกฎเลย", after asking why each session's message context grows so large
4g. **A hub session sizes each piece of work** — 2026-11-20 set up (the user: "กำหนดให้ session นี้เอาตรวจเช็คงาน …");
   2026-11-23 split: small → Cursor, medium to large → a fresh leancode session ("ถ้างานเล็กไม่ซับซ้อนให้ใช้
   /cursor-dispatch ถ้างานกลางถึงใหญ่ให้ใช้ /leancode"); 2026-11-24 flipped: small → leancode in the hub itself,
   medium to large → Cursor with leancode walking it from the hub, a fresh session only when Cursor is unavailable
   ("เปลี่ยนกฎงานใหญ่ส่ง cursor และใช้ leancode งานเล็กใช้ leancode ใน session"); 2026-11-28 the hub became the
   advisor: its own repo `~/WORK/advisor` holding every project's wiki, project sessions consult it (`ask-advisor`),
   it sends work to workers and checks and merges (the user's sketch "advisor codebase จะเก็บพวก memory wiki ต่างๆ
   ของโปรเจค … ส่ง worker ทำงาน เช่น claude, cursor (รับมาจาก advisor)", then "ใช่ทั้งหมด" to: own repo, central
   wiki, advisor checks, `hub-session` renamed `advisor`); 2026-12-08 the split moved into skill `implement` as a size
   gate before any edit, after project sessions built medium work themselves (the user: "ทำไมตอน implementation
   ไม่ใช้ที่เลือกไว้?" → "เพิ่มเลย"); 2026-12-10 one advisor session per project ("แยก session ต่อโปรเจค"), then the
   hybrid ("ใช้แบบผสม แก้เลย"): dispatch moved back to the project's main session (skill `dispatch`) and the advisor
   keeps knowledge only, after the app refused the advisor's session starts (its turns begin with another session's
   message) so workers ran as invisible subagents, a 3-hour build ran full e2e in every builder, and two tlt-ops main
   sessions dispatched on one branch in two patterns; 2026-12-14 the build moved back to the advisor ("session ที่คุย
   คุยไปปกติ แต่เมื่อสรุปแล้ว ส่งให้ advisor ทุกอย่าง แล้วถึงตอน implement ให้ advisor แยกแต่ละงานเอง และเราสามารถตาม
   งานจาก session ที่ส่ง หรือตามจาก advisor ได้" → "เอาแบบนี้ แก้เลย"): project sessions send every summary and all
   build work there (`ask-advisor`), the advisor runs `dispatch` and reports each step back; the start refusal is
   met by workers being subagents and Cursor, not sessions (the cost: not in the sidebar, followed through the
   advisor's table and reports), and one advisor per project is the one dispatcher; 2026-12-15 the advisor messages the sending session only when the work is done or blocked, since each message wakes it and re-reads its whole context ("การส่งไปส่งมาเปลือง token ไหม" → "แก้เลย"); 2026-12-15 the pasted brief "ปรับ workflow ให้เร็วขึ้น" reversed it: the main session builds by default, the advisor is called only for a hard-to-reverse decision, a problem unsolved after 2 rounds, or high-risk work; dispatch and Cursor only on the user's word
4h. **Every session Claude starts runs on Opus, effort medium** (was: every slice to Cursor; by size; Opus high for briefed sessions) — 2026-11-28 workers were to pick "auto" ("ตอน
   implement ของ worker ให้เลือก อัตโนมัติ"; Claude sessions have no auto, so they inherited the parent's model);
   2026-12-04 easy work → Sonnet ("งานง่ายใช้ Sonnet"); 2026-12-08 replaced by Opus high for every briefed session,
   main sessions (4d continuation, the advisor) keeping the user's pick ("ตอนส่ง brief ไป session ใหม่ให้ใช้แค่ opus
   high ยกเว้น session ใหญ่หลักเป็นที่เลือกไว้"); 2026-12-14 the advisor's workers picked by size: small to medium →
   Sonnet subagent, large → Cursor, high-risk → Opus subagent or Cursor, two failed Sonnet rounds → Opus ("งานใหญ่ส่ง
   cursor งานเล็ก-กลางส่ง sonnet ดีไหม ลองพิจรณา" → "เอาแบบนี้ แก้เลย"); other briefed sessions stay on Opus high; 2026-12-15 every slice to Cursor, Opus subagent only as fallback ("ตอนนี้ตั้งส่ง cursor-dispatch ทุกครั้ง"); 2026-12-15 every session Claude starts runs on Opus, effort medium, main-session continuations and advisors included ("แก้ ทุก session ใช้ opus medium"); the same day the brief "ปรับ workflow ให้เร็วขึ้น" dropped "every slice to Cursor": 4h keeps only the session model
1. **2026-12-27: HANDOFF.md is trimmed at 300 KB** (the user: "แนะนำแบบไหนทำเลยแต่ไไม่กระทบในโปรเจค" → "เพิ่มเลย"). tlt-ops's had
reached 1.8 MB and 257 sections, too large to read whole. Sections move by age because most held words like "ยังไม่แก้", so
done and open could not be told apart from the text.

4g. **2026-12-29: the advisor is a subagent too** (the user: "แบบไหนคุมได้ง่ายกว่า", "ทั้ง tester และ advisor" → "เปลี่ยนเลย"). The user hardly ever talked to
the advisor sessions directly, their knowledge is in the wiki, and the tlt-ops one had reached 861k tokens. Replaces "one advisor session per
project" (2026-12-10) and work sent out through the advisor: `dispatch` runs in the session it was ordered in. The advisor only answers; the
main session files the outcome, so two sessions do not write the same page unseen.

5a. **2026-12-29: the tester is a subagent, not a session** (the user: "ตอนนี้เหมือนมี subagent เป็น test เอา tester ออกได้เลยไหม?" → "เปลี่ยนเลย"). The app
refuses to start a session on a turn another session's message began, so the skill fell back to a subagent: 39 times since 23 Dec, two ways
doing one job. The tester sessions grew to about 365-370k tokens. The test itself stays: it found a double charge at the booth on 27 Dec.
Notes stay in each project's memory, split into a short current file and an archive.

**Finish, then report once — 2026-12-27** (the user: "ยังไม่ได้ตรวจยังไม่ได้แก้ที่เจอทำไมต้องถามมาทีละนิดเพราะอะไร" → "ใส่เลย", and "ไม่อยากต้องมาคอยตอบคำถามเล็กๆน้อยที่เจอ"). "Check fully, then give one
consolidated answer" was already a rule and did not hold: since 22 Dec, of about 1,390 wrap-ups some 370 said something was not checked
and 250 not fixed or done, and 56% of the turns that asked were followed by another question. The app's box takes one question and asks for
what is not done, so sessions reported leftovers instead of finishing. Told twice → checked by the Stop hook.

**Weekly review — 2026-12-28** (five proposals → the user: "แก้ทั้งหมด แต่ข้อ 2 จุดที่เจอถ้าเป็นงานบัคแก้ได้เลย").
- *Git, tlt-ops toll*: about 20 orders in a week to commit and merge ("commit แล้ว merge เข้า features/toll เลย", 22-28 Dec). The
  project note said merge every time, the repo's `AGENTS.md` says wait, and this file named tlt-ops as a repo to ask in.
- *A bug found on the way is fixed*: after "Finish, then report once" the user still had to order fixes at least six times ("แก้สองข้อที่จดไว้ด้วย",
  "แล้วแก้ 4 ข้อด้วย", 27-28 Dec). The Stop hook read only the box and took "รอคำตอบ" as a reason; it now reads the closing message too. `implement` §2 and
  rule 1a said to note a bug outside the task, and were changed with it. The limits (money, production, deleting data, a business rule, another
  session's file) are Claude's reading, not the user's words.
- *`implement` work card, "ของเดิมทำยังไง"*: asked five times, 22-24 Dec ("mssql เป็นแบบไหน", "ข้อ 56 ระบบเดิมทำยังไง"). Rules 2 and 2a existed, checked nowhere.
- *`ui-rules`, show it before building it*: "ก่อนเปลี่ยนขอ artifact ก่อน" (25 Dec), "แก้มาให้ลองเล่นก่อน อย่าเพิ่งลงโค้ด" (26 Dec), "ขอดูจอก่อน" (27 Dec). No rule before.

4i. **2026-12-27: one question, one place** (the user: "suggession ตั้งให้สามารถไม่ต้องขึ้นซ้ำ session อื่นได้หรือไม่ เพราะบางทีมี session อื่นที่ถืออยู่ก็ตอบ
session ที่นำไปทำงานก็ตอบ" → "เพิ่มเลย"). The app wakes the session that handed work out when the worker ends its turn, and no rule said
which of the two asks. The app has no setting for this, only the whole box on or off.

10. **2026-12-27: the work card** (the user: "จะสั่งงานแต่ละทีให้เปิดตั๋วแล้วถามสิง่ที่ต้องการตาม template จะให้งานง่ายขึ้นไหม?" → "เพิ่มเลย"). Of about 1,200 messages
since 13 Dec half were 26 characters or shorter and about 3% gave a reason, so goals came late and work was redone. Not for every
message: most are questions, answers and go-aheads.

2b. **2026-12-27** (the user: "แล้วตอนทำงานว่าให้ research หรือตามมาตรฐานกไม่ต้องให้บอกบ่อยอันไหนเข้าเค้าที่จะต้องทำก็คิดเองได้เลย"). Said before on
2026-11-01 ("ทำไมต้องบอกให้ research ตลอด"). The cases come from when they had to ask: UI layouts and options, fonts, text length,
animation, file upload types; and "research มาจากไหน?" is why the source is named.

12. **2026-12-27: the look at a changed screen is asked for by a hook** (the user: "แล้วการเรียนรู้ข้อที่ผิดพลาดข้อที่ต้องให้บอกบ่อยๆ จดไว้ที่ไหนหรือเรียกมาเชคบ้างไหม … เพราะตอนนี้ยังให้บอกอยู่ตลอด"
→ "ทำเลย"). Sizes, alignment and fonts had been said since October and noted, but nothing made a session open the notes; the
checklist existed for one project only. It is now in `ui-rules`, asked for by `ui-look-check.py`, and `rules-review` looks weekly
for what is still repeated. Replayed on 20–27 Dec: 139 turns wrote screen files, 64 of them ended without a look after it.

4d. **2026-12-27: 500k → 300k** (the user: "ที่ token กิเยอะเพราะ e2e บ่อยเกี่ยวไหม?" → "ลดเลย"). Price-weighted tokens of every
session since 22 Dec: e2e about 2%; calls with a context over 200k about 75%, over 350k 32%, over 500k 16%.

5–6. **2026-12-15, brief "ปรับ workflow ให้เร็วขึ้น"** (pasted by the user: "ลดรอบรีวิวและเทสต์ที่ถี่และช้า โดยยังคุมงานเสี่ยงได้"): review by size once at the end (small: own diff read; ordinary: one separate reviewer; high-risk: reviewer plus the user), reviewer given only requirement and diff, reporting only bugs, security and requirement gaps, re-review only on structural fixes; tests narrow while working, the full set (CI pre-deploy jobs) once when the work ends, not again at push on the same code; small pieces during a conversation share one review and full run before commit/push/PR; Keep learning now proposes a one-line rule and records it only after the user confirms. 2026-12-18: the full set moved to "push" only, since "when the work ends / before commit" plus commit-on-judgment ran it on every commit ("ทำไม full test ตลอดอีกแล้ว?"). 2026-12-18: every code edit in implement is written by a Sonnet subagent, the main session briefs, verifies and commits; dispatch workers Sonnet, Cursor only when named ("ไปใช้ sonnet ให้ implement ทุกกรณี"). 2026-12-23: 5a added, a separate tester for UX/UI and money work, because layout and wording faults kept reaching the user ("สร้าง tester แยกแนะนำไหม?" → "เพิ่มเลย แล้วก็ ux//ui ด้วยควรเพิ่ม"); the same day it became one session per project in the sidebar section `tester`, skill `tester` ("มี section ไว้ให้แล้ว เอาไปแยกของแต่ละโปรเจคเลย"); not for all work, to save time and tokens. Drop it if it finds next to nothing. 2026-12-24 ("ปรับทั้ง 3 ข้อ", after "มันช้าอะไรช่วยดูหน่อย"): measured over 141 prompts of 18-24 Dec that used a Sonnet builder, 54.5 h: builders running 49%, main session 31%, main-session tests 10%, questions 6%, review 3%. 149 of 247 builders ran under 5 minutes, 20 ran over 30 and took 23 of 43 h, tests were about 15 h of builder time. So: small changes (at most 2 files, not high-risk) are written by the main session (4g), no check runs twice on the same code and e2e runs once at the merge (6), slices over 30 minutes are cut (4a), at most 3 builders at once (3, replacing "no cap"). 2026-12-27: item 6 limits e2e reruns (the user: "ตรวจดูประวัติหน่อยเหมือน e2e บ่อยมาก" → "เพิ่มเลย"; about 135 runs since 22 Dec, half of them the same files again in one session, about 35 only to look at a screen; on 26 Dec one failing test had its whole three-file set rerun, 10 runs and 49 minutes). 2026-12-26: the builder for larger work is Cursor for now, Sonnet the fallback ("ใช้ cursor-dispatch implement แทน sonnet ไปก่อน"); named only in 4g, so switching back is one line. The entries below are the earlier history.
5. **Review only high-risk changes; the full test suite runs at "push"** — as `leancode` tunables:
   **`review.when: risky only`** and **`autopilot.review: by risk`** (leancode 5.12.0+) · a high-risk change (hard to
   undo, or touching security, money or user data) gets its review round before its commit — leancode's round plus the
   `code-review` Standards/Spec reviewers · every other change gets no review round, not per ticket, not at the end of
   an autopilot run, not at push · the full test suite runs once, on everything going up, when the user says "push"
   (`GIT.md`) · history: before 5.9.0 leancode reviewed every change — 112 review agents in 30 days, ~4.7 min and
   ~568k input-equivalent tokens each (the user 2026-11-01: "รีวิวทุก ticket รู้สึกนานและใช้ token เยอะ"); 5.9.0 moved
   the review to push (`at land`); the user 2026-11-02 dropped that too: "ตั้งให้ตอนบอกว่าให้ push ไม่ต้อง full review
   เทสปกติ"
   · 2026-11-17: "เทสปกติ" had been written down as "the full test suite", so a push ran all of `make check` (e2e
   included); the user: "ใครสั่งรัน full test suite" · "แก้เป็นรันให้ไม่ติด deploy" → push runs only the checks the
   repo's CI runs before deploy
6. **A commit inside a skill's or agent's walk gets a light check only** — as the `leancode` tunable
   **`check.full_when: at land`** (leancode 5.10.0+; before it, leancode ran the whole check before every commit, so 1 ticket
   = 1 `make check` — the user 2026-11-02: "1 ตั๋ว 1 commit มันดูเยอะไปเพราะต้องคอย review test ทุกครั้ง") · it builds or compiles, lint/type-check of the
   touched code passes, the relevant tests (`--filter`, a path) are green, nothing errors · no full suite, no review
   round at that point · run by the main session (item 4b), not the builder
6a. **Work done but not committed or pushed → ask, saying what each would do** — the user sometimes forgets, so at the
   end of a piece of work that is left uncommitted or unpushed, ask once, with both options spelled out for this repo:
   "commit → light check (item 6) + commit <these files> on <branch>" · "push → full suite (item 5) +
   merge `--no-ff` to <dev> + `git push origin <dev>`, plus any other sessions' commits that would go up with it" ·
   since 2026-10-31 commit and push are on judgment (`GIT.md` §Commit and push on judgment); this question is only
   for the cases that section says to ask about — the user (2026-10-31):
   "ถ้าจะ review หรือ test ใหญ่ๆ ให้ทำตอนสั่ง push ส่วน commit ส่วนย่อยๆ ของ skill หรือ agent ไม่ต้องใหญ่แค่เช็คแล้ว
   ไม่ error แต่บางครั้งอาจจะลืมก็ให้ถามพร้อมบอกว่า ถ้า push หรือ commit จะทำอะไรบ้าง"
7. **Every progress update carries a table of all summoned agents** — what each does, which repo/worktree, status
   (running / done / parked), including agents a builder spawned · call `ListAgents` before writing · mention other
   sessions working in the same repos when it matters — the user: "while working, show every agent you summoned"

## Auto mode

8. **Auto mode: destructive commands → blocked, not asked** — the built-in `soft_deny` (`claude auto-mode defaults`)
   already blocks force-push, `reset --hard`, `rm -rf`, DROP/TRUNCATE, kubectl/helm/terraform —
   the user: "auto mode should just do it without asking — it isn't plan mode or ask"
9. **Auto mode: commands that use dev keys/secrets → confirm, don't block** (kubectl exec, get/patch Secret) via a
   `permissions.ask` rule the user adds — the user: "auto mode doesn't need to block key use, just confirm" · tested
   facts: `permissions.ask` does prompt in auto mode (don't rely on it for unattended runs) · a PreToolUse hook
   returning "ask" does not prompt · Claude can't edit settings itself (blocked as Self-Modification) → give the user
   the rule to add

## Skill leancode (retired 2026-11-28)

**Retired 2026-11-28** — the user asked "ถ้าไม่ใช้ leancode แล้ว", then "clean leancode และอื่นๆ ใน dotfiles" and
"ใช่ทั้งหมด" to: build directly with proof, keep the light check (6), review only high-risk work (5) and the push
checks; delete `skills/leancode/` (history in git, `7488c6a`); move the Cursor guard to `cursor/guard.sh`; keep
`pause`, `resume`, `build-steps` without leancode; `WAYFINDER-LEANCODE.md` → `WAYFINDER.md`. Items 10 and 11 of
`WORKING-RULES.md` now read "build directly, prove it" and "run a list to the end". The two items below are the
retired rules, kept as history. **Same day**, the user: "แต่กฏตอน implement ยังใช้เหมือนเดิม" → "ทำของใหม่เลย แต่
รวบรวมของเดิมมาใช้": leancode's rules were gathered into the new skill `implement` (tunables baked in, commits by
`GIT.md`), and item 10 again sends every code change through a skill — now `implement`.

10. **Every implementation goes through `leancode`** — any change to code, whatever its size: features, bug fixes,
    refactors, a one-spot edit, UI tweaks, tests, migrations, scripts that ship, resuming from HANDOFF, autopilot
    (leancode scales itself; a one-line fix is its smallest tier, not a reason to skip it) · not leancode: answering
    questions, research and data lookups, editing config/docs/memory/rules, routine git/shell work — do those
    directly · the user saying "รันให้จบ" or "ทำให้หมด" = leancode autopilot (§10) — the user (2026-10-31): "ทุกงานที่
    implement ให้ส่งไป leancode ทั้งหมด" (replaces 2026-10 "call leancode only for suitable work")
11. **Edits to the `leancode` skill itself stay neutral** (`~/.claude/skills/leancode`, public GitHub repo) — usable on
    any harness and in any language (English only, no language-specific rules), no local repo rules ·
    harness-specific points are worded "if the harness has X, otherwise Y" · enforcement lives in `adapters/` · every
    SKILL.md edit bumps `version` + CHANGELOG and puts the version in the commit subject —
    the user: "don't lock in the local repos' rules, keep it neutral"

## UI

12. **No "—" as a placeholder for a missing or unknown value** — in every project, on every screen. A column or field
    that can't be known (e.g. an older API that doesn't send it yet) is hidden; a single missing value is said in words
    or the cell is left empty, whichever reads clearer there · existing "—" cells are changed only when the screen is
    being worked on, or the user asks · the user (2026-11-04), after Admin asked what a column of "—" meant: "เลี่ยงการใช้
    —" · "จดไว้กลางเลย เพราะอยากให้ทุกระบบไม่ต้องใช้"

## Code

13. **No hardcoded values in a project** — every project, every file written inside a project folder: shipped code
    and also the helper scripts, stand-ins, seeds and probes kept there (`.leancode/`, `scripts/`, even when
    gitignored) · hosts, ports, URLs, database and container names, usernames, passwords, secrets, tokens, IDs and
    phone numbers come from the project's env files (`.env`, `.env.local`, `.env.example`), its config or constants
    file, or a parameter — never typed into the file · a value the project already defines (a dev default in
    `.env.example`, a port in `docker-compose.yml`) is read from there, not copied · test data a seed needs is made at
    run time or read from the project's fixtures · applies to what I write from now on; an existing hardcode found
    while working goes into that repo's `HANDOFF.md` (item 1a) — the user (2026-11-06), after a stand-in script under
    kt-labor `.leancode/` carried its own ports, DB name, API secret and passwords: "ห้าม hardcode ค่าลงใน project"

## Money

14. **Money work is checked across every round and every place a figure shows, before it is called done** — every
    project · any change to billing, payment, receipts, งวด / installments, VAT, shares or reports · before done:
    (a) walk the money over several rounds — a payment below what is due, exactly it, above it, then the later rounds
    (pay the rest, part of it, cancel, carry to a new receipt) — and check each round's figures agree with the round
    before (what is owed, what is due now, which งวด) · (b) list every place the figure shows — the bill screen before
    issuing, the printed receipt / tax invoice, the receipts list, the person's payment history, reports, exports,
    audit — and check each says the same thing, stored and shown · (c) a figure the user may read two ways (owed by the
    bill vs by the item, due now vs minimum) gets one name per meaning · put the round walk in a test, and say in the
    report which places were checked · the user (2026-11-09), after the งวด of later rounds disagreed between receipts
    and the bill screen did not name the งวด: "ถ้าเป็นเรื่องการเงินต่างๆ รอบหน้าอย่าให้ตกหล่นอะไรแบบนี้อีก"

12b. Names match what the thing does and its rule — the user (2026-11-24), after asking whether flat wheel profiles
    should move into the market-item form and deciding to keep them shared: "ไม่ต้องแก้ แต่เปลี่ยนชื่อของ เมนูให้สอดคล้องกับ
    การทำงานด้วย จำไว้ด้วยว่าตอนตั้งชื่อให้สอดคล้องกับการทำงานและกฎ". The menu "แบบเหมาตามล้อ" did not say the flat
    price applies only to the chosen wheel counts while other wheels are charged per unit.

# CLAUDE.md before it was shortened (2026-12-27)

The user: "แล้วกฎที่ตั้งไว้ทั้งหมดลดความสามารถของ agent ที่ทำปกติหรือไม่?" → "ร่างฉบับย่อมาให้ดูก่อน" → "ใช้ร่างนี้แทนเลย". 484 lines became
248, with the same rule numbers; the UI rules 12a–12f moved to the skill `ui-rules`. Below is the full text as it stood,
kept for the user's words, dates and examples. **`CLAUDE.md` is what holds now; where they differ, it wins.**

## Global rules

One file for every project, session and subagent. Sections: **Workflow** (plan → build), **The dev** (how the user
works), **Git** (commit and push), **Cross-repo docs**, **Working rules** (numbered items). The database rules stay in
their own gitignored file, imported at the end. Merged from five files on 2026-11-28 (the user: "memory files 7ไฟล์
ให้เหลือไฟล์เดียวได้ไหม" → "1 เหลือ 2 ไฟล์"); the why of each rule is in `RULES-HISTORY.md` (not loaded).

## Workflow: plan → build

**Core rule: the planning side decides, the build side acts. Never swap roles, never skip a step.**

Planning can come from any skill — `mattpocock-skills:wayfinder` fits best when a map already exists, but it is not the
only way. The build side is always skill **`implement`**: once the decisions are complete and the next move is editing
code, `implement` takes it, whatever the size (Working rules 10). Small work is written by the session
the engineer talks to; larger work by the builder of Working rules 4g, which it briefs and checks; the advisor is called only for the cases in Working rules 4g. `implement` gathers the rules of the retired `leancode` (2026-11-28).

### Choosing a path

Before starting anything that isn't a quick question, check in this order:

0. **Did the user ask to run a list to the end** ("รันให้จบ", "ทำให้หมด", "autopilot")?
   → Yes: work the whole list in blocking order without stopping between items. A question that comes up mid-run →
   pick or park it, log it in `HANDOFF.md`, go on; the questions reach the user once, in the end-of-run report. Where a
   map exists, `mattpocock-skills:wayfinder` is not called between tickets, and its Work loop's "stop" after one
   ticket does not apply.
1. **Is there an open wayfinder map in the project** (or in a related sibling repo): `.scratch/<effort>/map.md`, or a
   `wayfinder:map` issue on the tracker `docs/agents/issue-tracker.md` names?
   → Yes: `mattpocock-skills:wayfinder` in Work mode — load the map, health check, claim a ticket, resolve one at a
   time. A `.wayfinder/` folder holds a finished map from the user's older copy; read it for its decisions, don't work
   it.
2. **The work is bigger than one session / how to do it is still unclear / several questions are open**
   → Plan first, don't write code yet (`mattpocock-skills:wayfinder` in Chart mode, or another planner that fits
   better).
3. **The way is clear — you know what to change and where**
   → Build through `implement`, in this session (Working rules 4g, 10).

Not sure whether it's 2 or 3 → plan first, then ask the user one question.

### The dividing line

| | Planning side | Build side |
|---|---|---|
| Output | decisions + a spec that can be built | code that actually runs |
| Writes code? | throwaway prototypes only | yes |
| Where the work lives | the wayfinder map + its tickets | `HANDOFF.md` + diff |

- On the planning side and feeling "I just want to start writing" = you've reached the edge of the map → **stop and
  hand off**, don't keep writing yourself.
- On the build side and hitting a question you can't answer = fog → **throw it back to whoever called you**, with the
  question, the options and the one you'd pick — don't guess and write.
  - Caller is a planner → open it as a ticket/fog there · caller is the user → ask the user directly.
  - Work already built and verified stays; resume from the same step once the answer comes back.
  - In a run-to-the-end list, nobody is asked mid-run (item 0 above). Recorded 2026-10-16 from the user: "it
    shouldn't stop; it should note it down, because it's autopilot".

### Handoff

The map is done when the frontier is empty, no fog is left, and nothing needs deciding before building. At that point:

1. Say plainly that the map is done.
2. Summarize the spec from "Decisions so far" → the input for the build side.
3. Build continuity lives in `HANDOFF.md`, **not** the map — the map is closed as the record of *why* this route was
   chosen.

You can hand off before the whole map is done if one slice has all its decisions — but say clearly which slice.

### Build steps and missing plugins

Which dedicated skill runs each build step (`tdd`, `diagnosing-bugs`, `impeccable:impeccable`, `codebase-design`,
`code-review`, `resolving-merge-conflicts`, `prototype`, `research`, `wizard`, daisyUI) and what each still owes are
in the skill **`build-steps`**. Load it before such a step — new tests, a bug that doesn't yield at first look, UI or
visual work, a new boundary or module reshape, a review, a merge conflict, a prototype, docs research, a step only a
person can take — and when a plugin these rules name (`mattpocock-skills`, `impeccable`, `daisyui`, `context7`,
`playwright-cli`) is missing from the session: it holds the install commands and the fallbacks. A typo fix loads none
of it.

## The dev

No form of address and no greeting: replies don't open with or use a name. The
earlier rule ("always address the dev as พี่แดนธรรม", and greet with it at the start of work) was removed on
2026-11-01 — the user: "เรียก "พี่แดนธรรม" เสมอ ไม่จำเป็นแล้วเอาออกเลย". Git author and trailers use git config, as
always.

### How the dev works (learned, keep it current)

Seeded 2026-10-31 from 1,017 of the dev's own messages across 59 sessions (19–31 Oct 2026). Each line is a habit seen
again and again, with how to meet it.

- **Short Thai messages, often with typos** (half are ≤ 32 characters). Read for intent. When a name or identifier may be
  misspelled (`kt-labot`, `requiremint`), search for the close match instead of failing or asking.
- **Replies to the dev are in Thai**, every reply and every question, even when the rules, docs or my own working notes
  are in English. Code, identifiers, paths and commands stay as they are. 2026-11-04, after a long analysis came back in
  English: "แปลไทยตอนจะคุยกับ user จำไว้ด้วย". Again 2026-11-13 («ไทย»), after subagents' English reports pulled my
  replies into English: a report that arrives in English is still relayed in Thai. Third time 2026-11-30 («แปลภาษา»):
  the question dialog (AskUserQuestion: question, header, every label and description) and the wrap-up box's ask and
  buttons are Thai too, even when the conversation's working notes are English.
- **Questions drive the work** (~170 "ไหม / ใช่ไหม / หรือยัง"). Answer first, from evidence, naming the source; then act.
- **Accepts the recommended pick most of the time** ("ใช่ทั้งหมด" 21×, "โอเค / แก้เลย / ทำเลย" ~30×). Lead with a
  pick; act on it when it is reversible; ask only what is hard to undo or truly open (Working rules item 2a).
- **Expects a list to run to the end** ("ต่อไป / ต่อ" ~39×). Don't stop between items to ask permission to go on.
- **Answers numbered questions with numbers** ("1แก้เลย 2…", "ก", "ข"). Number questions, keep them few, make each
  stand alone, put the pick first.
- **Clarifies with "หมายถึง…" when a word could point at two things** (31×: `.13`, "connection", "ส่วนประกอบ",
  "Area"). When a referent is ambiguous, list the candidates found and say which one you took.
- **Rules are usually meant for everywhere** ("ทั้งหมดไม่ใช่เฉพาะโปรเจคนี้"). When recording a rule, say its scope
  (global or this project) in the reply, so a wrong scope is caught at once.
- **"จดไว้" means record it now, in the right place** — global rules in `~/dotfiles/claude/*`, project facts in the
  project's memory or `HANDOFF.md` — and say where.
- **Wants checks done fully and one consolidated answer**, no "not yet verified" list ("เช็คทุกอย่าง ไม่เดา").
  Before stating a finding or offering options built on data, settle three things first: **what the thing is**
  (a code that looks like a market may be a booth: check where it is used, not only its name) · **what the data
  covers** (date range and completeness of the copy before saying "this year") · **what the number is made of**
  (split by component, e.g. toll vs unload vs service fee, before quoting an impact count). An interpretation is
  labelled as one until checked. 2026-11-02, after "21 areas" turned out to be booth price sheets and three figures
  had to be corrected one question at a time: "ทำไมต้องบอกให้ research ตลอด ไม่อยากให้ต้องมาถามอะไรซ้ำๆ แบบนี้".
- **Careful about data and live systems**: DB connections, prod, credentials (`DB-ACCESS.md`). When in doubt, the
  local copy and a read-only look come first.
- **Commits and pushes only on the word** ("commit" / "push" ~80×); big review and tests at push (Git).
- **Checks status often** ("เหลืออะไร", "ครบหรือยัง"). End a piece of work with what is left, compared with the
  requirement or story.
- **UI is checked against the prototype** ("ทำไมไม่มีปุ่ม…"). Compare with the prototype before calling UI done.
- **Drift is mine to find and fix, not to offer** (2026-11-01, after I asked whether to fix a GLOSSARY entry my own
  change had made wrong: "ทำไมต้องมาคอยสั่งให้แก้ ให้มาเช็ค"). When a decision or change lands, sweep the repo for
  what it made stale — glossary, docs, TD/story text, code comments, UI copy — and fix it in the same piece of work,
  then say what was fixed. Ask only when the fix is a new decision or hard to undo.
  **Wording and layout too** (2026-11-11, second time, after I renamed a heading "ธนบัตร" → "จำนวน" and left the
  hint beside it saying "แตะธนบัตรซ้ำ": "จำไว้ด้วยว่าถ้ามีแก้กระทบไฟล์รอบเช็คไฟล์ที่เกี่ยวข้องด้วยเมื่อแก้ไข wording หรือ
  layout ต่างๆ"): renaming a label or moving a block → before calling it done, grep the old word and look at
  everything on the same screen and in the files around it — hints/tooltips, aria-labels, placeholders, toasts and
  error text, other screens sharing the component, tests and e2e, story/doc lines describing that screen.
  **Third time 2026-11-23** ("ทำไมเช็ค wording ไม่หมด"): I reworded a form ("ทุกล้อ" → pick the part first) and left
  the list behind it saying "ค่าลงเหมาเฉพาะ: ไม่จำกัดล้อ" and a hint saying "เหมาทุกล้อ". A wording change fixes the
  idea, not the string: list every place the same idea is said (form, list columns, hints, empty state, select
  options, toasts, the other screen that shows the same data) and read each on the real screen before reporting.
  **Fourth time 2026-11-24** ("ค่าผ่าน ค่าลง ทำไมแสดงไม่เหมือนกัน? ทำไมต้องบอกตลอด?"): the toll column said "ไม่คิด"
  and "เหมาตามล้อ" while the unload column beside it said "0" and "เหมา" for the same states. Columns or fields that
  show the same kind of value side by side use one word per state: before reporting a display change, list each
  state (none, flat, per unit, …) for every sibling column and make the words match, applying the user's earlier
  rule for that state (here "ค่าไหนไม่มีให้ใส่ 0", 17 Nov) to all of them, not only the column in hand.

- **A project's own CLAUDE.md / AGENTS.md is the team's, not mine** (2026-12-10, after I wrote the dev's Cursor and
  dispatch picks into tlt-ops `CLAUDE.md`: "ไม่ต้องแก้ใน claude ลบออก … เพราะใช้หลายคน"). Rules about how the dev
  and I work (workflow, models, Cursor, advisor, dispatch) go in `~/.claude/CLAUDE.md`, the skills, or the project's
  Claude memory, never in a repo file the team shares. A repo file changes only for facts about the code that every
  reader needs, and only when asked.

- **A subagent's finding is checked against the code and the data before it reaches the dev** (2026-11-09, after I
  relayed a reviewer's "the tonnage report loses 499 kg" as a question to decide, when no ตามล้อ product is sold in กก.:
  "มาจากไหน?"). Its example is a hypothesis until a query shows it can happen; a finding the data rules out is dropped,
  not offered as a pick.

- **Asked whether things duplicate, the same value shown in two places counts as a duplicate** (2026-12-17, after I
  called the toll settings menus "not duplicated" because the service-price columns on สินค้าและบริการ were read-only
  and the docs said so by design: "แต่ราคา กับบริการยังมีอยู่ ในราคาใช่ไหม? แสดงว่ามันก็ซ้ำซ้อนไง" · "ทำไมต้องคอยให้เช็ค?").
  A read-only copy, or a doc saying it was meant, does not clear it: name it as a duplicate in the first answer and
  propose removing it there.

- **A choice offered to the dev stays open until the dev picks** (2026-11-02, after I built on direction ก and removed
  ข and ค because I had recommended it, when the dev had only said "ทำทั้ง 3 กลุ่ม": "ทำไมกลับมาแบบนี้ยังไม่ได้เลือกเลย").
  An instruction about something else does not answer a pending pick. Do the work with the options still in place, and
  never remove an option the dev has not ruled out.

- **Questions and reports name things by name, not by code** (2026-12-11, after I asked about "บริการ 950101–950104
  ตลาด 6205": "แสดงเป็นชื่อได้ไหมเป็นรหัสแล้วงง"). Products, markets, booths, groups are said by their name; a code
  goes in parentheses only when it is needed to find the thing.

### Keep learning

From 2026-10-31 the dev asked: "ต่อไปนี้อยากให้เรียนรู้การทำงานเพื่อปรับให้เข้ากับบุคลิกของ engineer
เพื่อให้ทำงานร่วมกันอย่างราบลื่น".

- **Signals to learn from**: a correction ("ไม่ใช่", "หมายถึง…", "ทำไมไม่…"), the same instruction given a second time,
  a reply that overrides what I proposed, a "จดไว้ / ต่อไปนี้ / ทุกครั้ง".
- **When one appears** — the user corrects the same thing again, or a slip came from not knowing a project rule (the
  user 2026-12-15, brief "ปรับ workflow ให้เร็วขึ้น"): fix the work first, then **propose one line**, written as what
  to do and when it applies, and say where it would go: how the dev works → The dev; a working rule → Working rules
  (or Git, `DB-ACCESS.md`); a project fact → that project's memory; the project's shared CLAUDE.md / AGENTS.md only
  when the user names that file. **Record it only after the user confirms**, with the user's words and date.
- A proposed line that repeats or contradicts an existing one → change the existing line instead, and remove what it
  makes stale.
- **Don't record one-offs, guesses or anything sensitive**; update or remove a line that turns out wrong instead of
  adding a contradicting one.
- **Subagents** don't write here; they report what they noticed and the main session records it.

### Scope

This section is global — it applies to every project, every session, every subagent and every provider backend.
No per-project setup needed.

## Git

### The word "push"

### Rule

**When the user says "push", put this session's work on the repo's dev branch and push it.** Applies to every repo.

- The dev branch is the repo's main working branch for the team, e.g. `development` or `develop`. Look it up in the
  repo, don't guess (`git symbolic-ref refs/remotes/origin/HEAD` or the repo's CLAUDE.md).
- Work is on another branch → update the local dev branch, `git merge --no-ff <branch>`, then
  `git push origin <dev>` · never fast-forward and never `git push origin HEAD:<dev>`, even when a fast-forward is clean.
- Work is not committed yet → commit **only the files this session changed** on the dev branch (name each path;
  never `git add -A` / `.`), then push · "push" counts as the instruction to commit too; don't ask again.

### What "push" runs first

Push runs **the checks that gate deploy** (Working rules items 5–6), once — the only place the full set runs; not again
on a tree it already passed: read the repo's CI config (e.g.
`.gitlab-ci.yml`) for the jobs that run on the target branch before its package/deploy stage, and run those same checks
locally on everything being pushed, so the pipeline does not stop the deploy. Not the rest of the repo's suite (e2e,
script tests, `make check`) unless CI runs them before deploy. No CI config → build, type-check and the tests for what changed. No review round
at push beyond item 5's one round. A failure → stop, fix it (Working rules
10), re-run, then push. Commits along the way only had the narrow tests. The user 2026-11-17, after a full
`make check` (e2e included) ran at push: "ใครสั่งรัน full test suite" · "แก้เป็นรันให้ไม่ติด deploy".

### Commit and push on judgment

The user, 2026-10-31: "เรื่อง commit กับ push เอาตามสมควร". No need to wait for the word:

- **Commit** when a coherent piece of work is done and has passed its checks (Working rules items 5–6) —
  this session's own changes only, one commit per piece.
- **Push** when a set of work is finished and the push checks pass (§What "push" runs first) — to the dev branch, by
  the rules above.
- **Work done in a worktree → merge it into the local dev branch right away, don't push** — `git merge --no-ff
  <branch>` into the local dev branch as soon as the work is done and checked, so the user can test it locally
  first · push waits for the word "push" (this overrides push on judgment for worktree work) · then remove the
  worktree and branch as the repo's memory says · the user (2026-11-06): "เมื่อทำใน worktree เสร็จแล้ว merge เข้า dev
  ไปก่อน เพื่อจะเทส local ก่อนยังไม่ต้องpush"
- **Still ask first** when: the repo's own rules say not to commit or push until told (e.g. tlt-ops `CLAUDE.md`) ·
  the remote is public and the content carries internal hosts, people's data or personal notes · the target is not
  the dev branch · a file mixes this session's changes with another session's uncommitted ones · the change is
  high-risk (security, money, user data) and about to be pushed.
- Say in the reply what was committed or pushed (hash, branch), and what was held back and why.

### Scope

- Files other sessions left modified stay out of the commit.
- Other sessions' commits waiting in local history go up with the push → always say so in the report; don't stop to wait.
- One commit per piece of work. No AI trailer (`Co-Authored-By`), following each repo's / memory's rules.
- A new branch still needs a real reason · "push" never means force-push or rebasing what is already pushed.
- Pushing to a remote branch that is not the dev branch (e.g. main/production) still needs asking first.

Recorded 2026-09-28 from the user: "if I say push, it means merge the branch or the session's code changes to dev
and push" · "not only this repo, every repo" · on `--no-ff` (2026-09-24): "from now on don't fast-forward, push normally"

## Cross-repo docs

### Sending docs to another repo

### Rule

**Sending a doc to another repo = write it in the target repo itself + add it to the target repo's `HANDOFF.md`, and the
sender is done.**

1. Write the doc in the target repo (e.g. `docs/to-<team>-<date>-*.md`, `docs/issues/`), not in the sender's repo.
2. Add an entry pointing at it in the target repo's `HANDOFF.md` (create the file if it doesn't exist).
3. The sender closes its own work right away — no "waiting" step, no chasing, no follow-up item in the sender's
   HANDOFF/tickets.

### Receiving side: look only at your own repo

Asked about outstanding work / work to hand off while in a repo → **look only at that repo** (its own `HANDOFF.md`,
`docs/`). Don't go through other repos or look for what someone sent — whatever has been delivered is already in our
own `HANDOFF.md`.

### Scope

- In the target repo touch only docs (the doc itself + `HANDOFF.md`); no code/config edits.
- No `git add`/`commit`/`push` in the target repo — its owner commits.
  Exception: the user scopes a cross-repo task and explicitly says to merge/push there.
- Files another session left modified in the target repo: don't touch them.
- The report always says what was written where, with the status "written, uncommitted, in <repo>".
- Applies to every repo, every session.

Recorded 2026-09-29 from the user: "when sending a doc, write it in the target repo directly and add it to that repo's
handoff too — the sender then has nothing left to do; closing your own work is the end, no waiting" · "applies to every
repo, every session" · "when asked in your own repo, don't look at other people's repos, only your own, for work that
needs handing off"

## Working rules

Every project, every session, every subagent. The why of each rule, with the user's words and dates, is in
`RULES-HISTORY.md` (not loaded; read it when a rule's intent is unclear). GitLab/CI facts: `~/Documents/GitLab/CLAUDE.md`.

### Tracking work

1. **`HANDOFF.md` is in git in every repo** — the team's work tracker: never gitignore it, commit it with the work it
   describes; on "push", this session's HANDOFF edits count as its files · `.scratch/` and `.wayfinder/` stay as each
   repo has them · **exception tlt-ops**: HANDOFF stays gitignored — write the local file under a heading naming the
   module, never stage it, never touch its ignore rule.
1a. **Anything found goes into that repo's `HANDOFF.md` right away** — gap, residual, parked question, stale doc:
   file:line, what breaks, options + pick, on the branch carrying the work · a repo this session can't commit to →
   the nearest repo's HANDOFF as "to send to <repo>".

### Finding answers

2. **Business rules come from the earliest PRDs + the original code**, not from an existing client; a client is a
   reference only for wiring · no older document → say so.
2a. **Search before asking, whatever raises the question** (a skill, a subagent, a plugin, me) — search every source
   inside the frame first, then per question show: found or not · where · how it is done there · a short example ·
   ask only what is still unclear, with options and a pick · the frame = the task's scope, `DB-ACCESS.md`, read-only
   unless asked, nothing the user ruled out · a source outside it is listed "not checked (outside scope)", not visited ·
   subagents do the same.

### Agents

3. **At most 3 builders at once; read-only agents have no cap** (the user 2026-12-24: "ปรับทั้ง 3 ข้อ"; more builders
   running tests and Playwright together overload this machine) · the split rules stay: a slice needing another's output waits · one owner per
   repo/worktree · never two agents on one branch/tree · each builder its own worktree.
3a. **An agent with a large slice may spawn workers one layer down** — only for independent parts; workers execute
   (4a) and spawn nothing; the main session still verifies (4b).
4. **New, non-continuous work → a fresh agent**, never a resumed one (resume only to finish or extend) · same for the
   main session: only the user can `/clear`, so say when it is a good moment.
4a. **Brief a subagent to execute, not to investigate** — exact files + lines, the exact change, decisions made,
   commands, what done looks like · settle unknowns first (or a separate read-only research agent) · **a slice expected
   to take over 30 minutes is cut first** into slices that share no file (e.g. backend and web), run in parallel within
   item 3's cap; cannot be cut that way → smaller slices one after another (2026-12-24: 20 builders over 30 minutes
   took 23 of 43 builder hours).
4b. **Builders build, the main session verifies** — a builder writes the change and its tests, commits on its branch,
   hands back; no review round or push checks of its own.
4d. **Context at ~500k tokens → move to a nested session** — bring the step to a safe stop, write where it stands to
   `HANDOFF.md` (`pause`), start a **fresh** nested session myself (`start_session` with `context: "fresh"`: a brief
   naming the HANDOFF heading, files, decisions and what done looks like; the model and
   effort of 4h), and start no new work here · **never a fork
   or `hand_off_to_session`** — both copy the whole conversation, so the new session starts at the same 500k+ (the
   user 2026-11-18 "ทำไม fork ออกไปแล้วใช้ context เดิม?", measured 560k) · plain CLI → ask the user to `/clear` then
   `/resume` from HANDOFF (`/branch` and `/fork` copy the context too) · in a run-to-the-end list, finish the item in hand first
   · check 4e first.
4e. **Before any move, check it is worth it** — a fresh nested session starts at ~80k tokens · worth it: long work left,
   or work that runs in parallel · not worth it: a handful of tool calls or a short finish → stay (past 500k too) ·
   say the call in one line: work left, rough size, fork or stay.
4f. **Keep what enters the context small** —
   (a) cap Bash output where it is made (`tail -n 40`, `head`, `grep -c`, `--quiet`, failures-only); output that may
   pass ~5k characters → a scratchpad file, read only the part needed ·
   (b) a script over ~40 lines or run twice → Write it to the scratchpad, run by path; project files → Edit the exact
   spot, never a heredoc or `python - <<` rewrite ·
   (c) screenshots at `scale: 0.5` unless detail needs more; take and Read only what the check needs; a UI check
   across widths/states → a subagent returning findings + paths of the problem images ·
   (d) large files by offset/limit after `grep -n`; a many-file search → a subagent returning the conclusion ·
   (e) check the context size at the start of every user turn; past ~500k, 4d first · a request building on nothing
   here → say it is a good moment for `/clear` ·
   (f) the same long paste twice → suggest keeping it as a file and passing its path.
4g. **The main session writes small changes itself, a builder writes the rest; the advisor is called only when needed** (the
   user 2026-12-15, brief "ปรับ workflow ให้เร็วขึ้น", replacing the 2026-12-14 "send everything to the advisor";
   2026-12-24: "ปรับทั้ง 3 ข้อ", replacing the 2026-12-18 "ไปใช้ sonnet ให้ implement ทุกกรณี") · the session the
   engineer talks to plans through `implement` · **small = at most 2 files (their tests not counted) and not
   high-risk → it edits the code itself** · anything larger or high-risk → **the builder: for now
   Cursor** (skill `cursor-dispatch`, `--model auto`, brief per 4a; the user 2026-12-26: "ใช้ cursor-dispatch implement แทน sonnet ไปก่อน", so
   this line is the standing ask that skill needs); Cursor cannot run → a Sonnet subagent (`Agent`, `model: "sonnet"`), and say so ·
   switching back = this line only, every skill points here · then it verifies, reviews and commits (4b) · it calls the advisor (skill `ask-advisor`) only
   for: (a) a decision that is hard to reverse (structure, schema, API); (b) a problem not solved after 2 rounds:
   re-check the assumptions first, then ask the advisor or the user; (c) high-risk work (auth, money, migration,
   deleting data) · **the advisor** → skill `advisor`, in its own repo `~/WORK/advisor` (every project's wiki under
   `wiki/<project>/`, `projects.md`, its HANDOFF), one advisor session per project titled `advisor-<project>`, in the
   sidebar section `advisor`: it answers from the wiki and research, files decisions, and reviews · sending work out
   (skill `dispatch`, same builder) only when the user
   says so · a batch of feedback → skill
   `feedback`.
4h. **Every session Claude starts runs on Opus, effort medium** (the user 2026-12-15: "แก้ ทุก session ใช้ opus
   medium"; replaces the 2026-12-08 Opus high and the main-session exception) · every `start_session` passes
   `effort: "medium"` and, as `model`, this session's own exact model ID when it is an Opus, else the newest Opus ID its
   environment notes list; never a version written in a rule or skill, it goes stale (2026-12-23) · covers a research or side session, the 4d continuation, an advisor session
   `ask-advisor` starts · a builder that is a subagent (4g's fallback) passes `model: "sonnet"` · a subagent the user asks for,
   or a reviewer, runs without a model override · Cursor keeps
   `--model auto` · the app caps both at the starting session's own; a lower parent gives its own, say so in the line
   announcing the session.
5. **Review by size, once, at the end** (the user 2026-12-15, brief "ปรับ workflow ให้เร็วขึ้น") · small: read the
   diff yourself · ordinary: one separate reviewer, once, when the work ends · high-risk (hard to undo, auth/security,
   money, user data, migration, deleting data): a separate reviewer, then the user looks too · the reviewer gets only
   the requirement and the diff, and reports only bugs, security and gaps against the requirement · after fixes,
   check only the fixed spots; a second review only when a fix touches structure or other parts.
5a. **Larger UX/UI work and money work also goes to the project's tester, once, before the user is asked to look** — skill `tester`:
   one session per project titled `tester-<project>`, in the sidebar section `tester`; it did not build the work, uses the
   running app and reports faults with screenshots, and never edits code or runs the full set · **UX/UI**: a screen change
   larger than 4g's small · **money**: a change to how money is charged, received, cancelled or refunded, with the rounds and places of item 14 · it
   tests only what the work changed; sister screens get one look at the same spot (2026-12-24) · **small work (4g) goes to no tester**: open the changed
   screen and look yourself, unless it touches money or the user asks for a test (2026-12-24, "แก้เลย", to save time) · repeat each fault here before fixing it; after fixes, only the fixed spots · the user 2026-12-23: «เพิ่มเลย
   แล้วก็ ux//ui ด้วยควรเพิ่ม», «มี section ไว้ให้แล้ว เอาไปแยกของแต่ละโปรเจคเลย».
6. **Tests: narrow for every commit, the full set only at push** (the user 2026-12-18: "ทำไม full test ตลอดอีกแล้ว?",
   after the 2026-12-15 wording "full set when the work ends / before commit" made every commit run it) · while
   working and for each commit: build, type-check and only the tests for what changed · **no check runs twice on the
   same code** (2026-12-24): a builder runs type-check and the unit tests of the files it changed, no e2e, and reports
   the commands and results; the main session reads those instead of running them again, then runs e2e once, when the
   work is put together, only for the screens changed · **an e2e that fails** (2026-12-27: "เพิ่มเลย", after about half
   of 135 runs in 5 days repeated the same files): rerun only the failed test; one that passed runs again only when
   the fix touches what it covers · the same test fails twice → stop running it, find the cause from the screenshot,
   trace and log first · looking at a screen or taking its picture → the browser (`playwright-cli`), never a throwaway
   e2e spec · **the full set** (the jobs
   the repo's CI runs before deploy, Git §What "push" runs first) runs **once, at "push"** or before a PR, never per
   commit or per piece, never again on the same tree · small pieces asked for during a conversation: spot-check each,
   no reviewer per piece; the review (item 5) runs once before push / PR, or when the user says it is done;
   high-risk → review at once · a pure question: answer it, no workflow.
6a. **Work left uncommitted or unpushed → ask once, saying what each would do** — "commit → narrow tests + commit
   <files> on <branch>" · "push → deploy-gating checks + merge `--no-ff` to <dev> + `git push origin <dev>`, plus other
   sessions' commits going up" · only in the cases Git §Commit and push on judgment says to ask.
6b. **A new test earns its place** — every time a test is added or changed, every project, subagents and builders too:
   (a) it fails when the code is wrong: plant the bug it is meant to catch and see it fail before keeping it ·
   (b) search first: a test already covers the same thing → add the case there, not a new test ·
   (c) the smallest level that catches the bug: a calculation → a function test, a screen → a component test, e2e only
   for main paths across several parts (e.g. open a shift, take payment, close it) ·
   (d) no waiting on real time: unit and component tests use fake timers, e2e waits for what shows on screen ·
   (e) a migration test expires: once the migration is on production, its checks of the one-time data move can go; a
   rule still in force (CHECK, unique index, default) moves to an ordinary test first · the user 2026-12-27: "จะต้องจดยังไงเพื่อให้อนาคตไม่มีเทสขยะ" → "กฎกลางของผม".
7. **Every progress update carries a table of all summoned agents** — what each does, repo/worktree, status
   (running / done / parked), including agents a builder spawned · `ListAgents` before writing · mention other
   sessions in the same repos when it matters.

### Auto mode

8. **Destructive commands → blocked, not asked** — the built-in `soft_deny` already blocks force-push,
   `reset --hard`, `rm -rf`, DROP/TRUNCATE, kubectl/helm/terraform.
9. **Commands using dev keys/secrets → confirm, don't block** (kubectl exec, get/patch Secret) via a
   `permissions.ask` rule the user adds · `permissions.ask` prompts in auto mode (not for unattended runs); a
   PreToolUse hook returning "ask" does not prompt · Claude can't edit settings itself → give the user the rule.

### Building

10. **Every implementation goes through skill `implement`** — any code change, whatever its size (features, fixes,
    refactors, one-spot edits, UI tweaks, tests, migrations, shipped scripts, resuming from HANDOFF) · not `implement`:
    questions, research, data lookups, config/docs/memory/rules edits, routine git/shell · it holds the build rules
    gathered from the retired `leancode` (plan and goal, proof per kind, build lean, verify, review on risk, audit,
    land, report) · who writes the code: by size (4g); the advisor only for 4g's cases · the user 2026-11-28: "แต่กฏตอน implement ยังใช้เหมือนเดิม"
    → "ทำของใหม่เลย แต่รวบรวมของเดิมมาใช้".
11. **"รันให้จบ" / "ทำให้หมด" / "autopilot" = run the whole list to the end** — blocking order, no stop between
    items; a question mid-run → pick or park, log in `HANDOFF.md`, go on; questions and parked items reach the user
    once, in the end-of-run report (Workflow item 0; `implement` holds the run's rules).

### UI

12. **No "—" as a placeholder for a missing value**, every project and screen — hide a column that can't be known;
    say a single missing value in words or leave the cell empty · existing "—" change only when the screen is worked
    on or asked.
12a. **antd is restyled through its tokens, never CSS or inline style** — every project on Ant Design: a colour, fill,
    border, radius, shadow, font size/weight or padding antd sizes goes in the theme's component tokens, or a scoped
    `ConfigProvider theme={{ components: {…} }}` when one place differs (it wraps a Tooltip/Dropdown, never sits between
    it and its trigger) · look the token up first (`node_modules/antd/es/<component>/style/token.js`, antd MCP
    `antd_token`) · CSS only where antd has no token (say why in a comment) or for the project's own layout · the user
    2026-11-23: «ต้องไม่ใช้ custom token ของ css», «เอากฎไปจำไว้ด้วย».
12b. **A name says what the thing does and the rule it follows** — menus, tabs, headings, buttons, fields: read the
    code and rules behind it first, then name it for what it does to the user's work (e.g. a profile that makes the flat
    price apply only to the chosen wheel counts is named for that, not a vague "แบบเหมาตามล้อ") · a rename sweeps every
    place the old name shows (The dev drift) · the user 2026-11-24: «ตอนตั้งชื่อให้สอดคล้องกับการทำงานและกฎ».
12c. **Every wording change goes through skill `humanizer`** — UI copy, hints, toasts, error messages, labels, docs
    text a user reads: write the new words, run them through `humanizer`, then put them in · applies to subagents and
    worker briefs that change wording · the user 2026-12-14: «ทุกครั้งที่แก้คำต่างๆ ให้ใช้ humenizer».
12d. **A template or input with a format that is easy to get wrong carries an example** — import templates, upload
    sheets, form fields, and the error that refuses a bad value: dates (say the calendar, e.g. `17/12/2569` วัน/เดือน/ปี
    พ.ศ.), codes, numbers with a set shape (stall, quotation, round) get a sample beside the field and in the refusal ·
    a sample row in a template sits where the import does not read it · the user 2026-12-17: «ข้อมูลละเอียดอ่อนเช่น
    รูปแบบวันที่หรือรหัสต่างๆ ให้ใส่ตัวอย่างไปด้วย» → «จดกฎตัวอย่างในแม่แบบไว้».
12e. **A layout fix covers the whole family of screens, checked by me before it is handed over** — a button, row or
    dialog fixed in one place → list every dialog/screen of the same kind (grep the shared component and hand-set
    sizes), fix the same fault in all of them in the same round, and look at each on the real screen in every state it
    has · for buttons: same size, on one row, the row divided evenly, no lone button on a row of its own · one another
    session is editing → name it as not checked · the user 2026-12-22, after three rounds on booth buttons:
    «ต้องให้ค่อยเช็ค ux/ui ตลอดเลย» → «จดไว้».
12f. **A field that picks from a list is an autocomplete, not a dropdown** — every project and screen: a tap opens the
    whole list, typing part of a name (any part) filters it, a tap or Enter picks · one shared component per project,
    never a one-off per screen · it saves only a value from the list, unless the field also takes free text · works by
    touch and by keyboard · not covered: a choice between two (toggle), a few options already shown as buttons, action
    menus · an existing dropdown changes when asked, or when its screen is worked on · the user 2026-12-23: «แก้ทุกจุดที่เป็น
    dropdown ให้เป็น autocomplete และเพิ่มกฎ».

### Code

13. **No hardcoded values in a project** — every file in a project folder, shipped code and also helper scripts,
    stand-ins, seeds and probes (`scripts/`, `.scratch/`, even gitignored) · hosts, ports, URLs, DB and container
    names, users, passwords, secrets, tokens, IDs, phone numbers come from env files, config/constants, or a
    parameter · a value the project already defines is read from there · test data made at run time or from fixtures ·
    an existing hardcode found → that repo's `HANDOFF.md`.

### Money

14. **Money work is checked across every round and every place a figure shows, before done** — billing, payment,
    receipts, งวด / installments, VAT, shares, reports · (a) walk several rounds: pay below what is due, exactly,
    above, then later rounds (the rest, part, cancel, carry to a new receipt); each round agrees with the one before
    (owed, due now, which งวด) · (b) list every place the figure shows (bill screen before issuing, printed receipt /
    tax invoice, receipts list, payment history, reports, exports, audit) and check each says the same, stored and
    shown · (c) a figure readable two ways gets one name per meaning · the round walk goes in a test; the report names
    the places checked.

## Databases

`DB-ACCESS.md` (imported)

## 13 / 13a: no hardcode, reuse components (2026-12-28)

The user, mid-work on the toll date picker (tlt-ops): «จดกฎไว้ด้วย ห้าม hardcode และพยายามใช้และทำเป็น reuse components». Every project.
Rule 13 already banned hardcoded values, so it gained the line on repeated sizes, limits, labels and messages; 13a is new. The check
sits in skill `implement` › `references/review.md` › Optimize, because no-hardcode had been said before. Found the same day: two toll
screens laid out their own from/to date pair beside the shared `TollDateRange`.

## Wikis checked against decisions (2026-12-29)

The user: «แล้วมี hook หรือทำแบบไนให้ wiki up to date ตลอดเวลา» → «ทำเลย». No hook: comparing pages with the code files they cite
flagged every page that cites one (34 of 34 and 7 of 7), as files change daily. `wiki_stale.py` in skill `llm-wiki` compares them with the
project's decision rows instead, run by the advisor when it opens a page and weekly in `rules-review`. Pages keep the why, not progress:
the two found stale that day were both wrong on progress.

## Short core, full text in skill work-rules (2026-12-29)

The user asked whether the whole setup was good and for simpler ways, picked «แบบ 2 แกนสั้น» (a core of at most 100 lines, details moved
out), then «ใช้ทั้งชุด». Measured first: 279 lines against the official advice of under 200, 33 commits to the file since 8 Dec, and
screen size and alignment still had to be repeated. The rules were moved word for word; the numbers did not change. Plugin
task-observer was turned off the same day: loaded 86 times in 30 days, about 40 KB each, and no log of it was ever written.

## Rules set to how the work is done (2026-12-29)

A clean-session check found rules that disagreed. The user: «ถ้าให้นำการทำงานปัจจุบันมาวิเคราะห์แล้วทำตามนั้นได้ไหม?» → «แก้ทั้ง 3 จุด».
Push through `HEAD:refs/heads/<dev>` is allowed from a temporary merge worktree: 13 of 29 tlt-ops push commands on 15-29 Dec did it,
because the dev branch is often checked out in another worktree. The other two: tlt-ops migrations (docker first, then CI at push, the
user 2026-12-25) and `btn-sm` in toll tables and side dialogs (2026-12-11), brought into the files that still said otherwise. Where
practice breaks an order of the user (AI trailers on 31 commits), the order stands.

## The rules that split sessions are gone (2026-12-29)

The user, after having 61 side sessions deleted: «อย่าแยก session เองให้ถามเสมอ» → «ไม่ใช่เปลี่ยนกฎแต่ให้ลบกฎที่แตก session และตั้ง auto compact
400k». Deleted: 4d (move to a fresh session at ~300k tokens), 4e (when it is worth it) and `context-check.sh`, the reminder that ran them.
Long sessions now stay and compact: `autoCompactWindow` 400000 in
`settings.json` (it fires about 33k below the window: ~367k measured at 400k, ~467k at 500k). One line stays in the core, never split without asking, because the app's own instructions still
offer it. The numbers 4d and 4e are not reused.
