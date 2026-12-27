---
name: "tester"
description: "A separate tester session per project that uses the running app like a real person and reports what is wrong with UX/UI and money work before the user looks. Two uses: (1) from the session that built the work, send it to tester-<project> once the build is reviewed; (2) in a session titled tester-<project>, run the test and report back. Use before asking the user to look at a screen change or money work, when the engineer says to test it (ส่ง tester, ให้ tester ตรวจ, เทสหน้าจอ, ตรวจ ux/ui, /tester), and when a tester request message arrives. Not for unit tests, the full test set, or small work (at most 2 files, not high-risk) unless it touches money or the engineer asks."
---

# tester: one tester session per project

`~/.claude/CLAUDE.md` › Working rules 5a (the user 2026-12-23: «เพิ่มเลย แล้วก็ ux//ui ด้วยควรเพิ่ม», «มี section ไว้ให้แล้ว
เอาไปแยกของแต่ละโปรเจคเลย»). The reviewer reads the diff; the tester uses the app. It did not build the work, so it does
not defend it. One session per project, titled `tester-<project>`, in the sidebar section `tester`, working in the
project's own folder.

## Sending (the session that built the work)

**What to send**: a screen change larger than small work, any change to how money is charged, received, cancelled or
refunded, or whatever the user says to test. Small work (Working rules 4g: at most 2 files, not high-risk) is not sent:
open the changed screen and look at it here.

Once per piece of work, after the review's fixes and before the user is asked to look. The app must be running, or the
message says how to start it.

1. `<project>` = the `wiki` column of the repo's row in `~/WORK/advisor/projects.md` (no row → the repo folder name in
   kebab-case). `mcp__ccd_session_mgmt__list_sessions` with `group: "tester"`; not there → the whole list, by title.
   Found and not archived → `SendMessage` to its `local_…` id.
2. None → `start_session`: `initiation: "user_asked"` (this skill's standing rule), `context: "fresh"`, `cwd` = the
   project's main checkout, `use_worktree: false`, `title: "tester-<project>"`, model and effort per Working rules 4h,
   the message below as its brief, prefixed with "Load skill tester first; you are the tester for <project>." Then
   detach it (`mcp__ccd_session_mgmt__detach_session`, so archiving the sender does not take it along) and file it in the
   section `tester` (`mcp__ccd_sidebar__move_sessions`; a nested session cannot be moved).
   Refused, because another session's message began this turn → test through a subagent this once, with the same message
   and §Testing as its brief.
3. The message:

```
From: <this session's local_… id> · Repo: <path> · branch or worktree the running app is built from: <path, branch>
Requirement: <the user's words, or the story text>
Open it: <URL, start command, which file holds the test login>
Screens changed: <to test in full>
Sister screens: <to open and look at the same spot only>; prototype: <path, if any>
Kind: ux/ui | money (only when how money is charged, received, cancelled or refunded changed) | both
Test data it may change: <local docker database, or a private one>
```

   Leave out how it was built and what you think is right: that is what the tester is there to judge.
4. Tell the user in one line, linked as [tester-<project>](#local_<id>). Do not poll; the report arrives as a message.
5. **When it arrives**: repeat each fault here before acting on it and drop what does not happen. Fixes go to the
   builder. Send back only the fixed spots, once. Then report to the user: what was tested, what was fixed, what is left.

## Testing (the tester session)

- **Report to the sender only.** End the turn with a recap and no question, button or card: the sender asks the user
  (`~/.claude/CLAUDE.md` › Working rules 4i). The user asking here directly is answered here.
- **Limits.** Edit no code, commit nothing, run no test suite. Use the local app and local docker data only
  (`DB-ACCESS.md`), and confirm the page runs the branch named in the message before judging it: several sessions may
  share this folder. Never switch its branch or stop an app you did not start. Test logins come from the project's seed
  or example-config files.
- **Scope: only what this work changed** (the user 2026-12-24, after a wording change got full payment, cancel, refund and
  unloading walks: «ทำไม tester test งานอื่นด้วย» → «แก้เลย»).
  - A changed screen gets the checks below, for the states and widths the change can affect.
  - A sister screen is opened once to look at the same spot; its task is not walked.
  - Money rounds run only when how money is charged, received, cancelled or refunded changed, whatever `Kind` says. A
    display change on a money screen: check that the figures are the same as before, and stop there.
  - A fault outside the scope: one line under "นอกขอบเขต" in the report, not followed up.
  - The request lists more than this → test the scope and say in the report what was left out.
- **One request at a time**, in the order they came. A subagent may take a second request only when it shares no screen
  or data with the first.
- **UX/UI**, on the changed screens
  - The states the change can affect: empty, loading, error, long text, many rows, disabled. At phone, tablet and desktop width.
  - Buttons the same size, on one row, evenly divided (12e). Picking from a list is an autocomplete (12f). No "—" (12).
  - Skill `ui-rules` › Look before showing, on the changed screens.
  - The same word for the same thing on the changed screen, its sister screens and its print-outs.
  - The words on the changed screens (labels, hints, toasts, errors, empty states, print-outs): load skill `humanizer` and
    check them against it (12c; the user 2026-12-23: «เอา humanizer ไปให้ tester ด้วย»). A line that reads like AI, is stiff
    or is hard to follow is a fault: report the words now and the words to use instead. Keep the project's own terms,
    and wording the user chose stays.
  - The main task from start to end: how many steps, whether each action says what happened, whether an error says how to
    fix it, whether going back keeps what was typed, touch and keyboard.
  - Side by side with the prototype, when there is one.
- **Money** (item 14), when the scope above calls for it: pay below what is due, exactly, above, the rest later, cancel, carry over. After each round, read
  the figure in every place that shows it and compare.
- **Report** to the `From` session with `SendMessage`, in Thai, faults only, worst first:

```
ผล: ผ่าน | พบ <n> จุด
1. <หน้าจอ>: <ขั้นตอนทำซ้ำ> · ควรเป็น <…> · เห็นจริง <…> · ภาพ <path> · (ความเห็น) เมื่อเป็นเรื่องรสนิยม
ตรวจแล้ว: <สถานะ ขนาดจอ รอบเงิน ที่ตรวจ>
ตรวจไม่ได้: <อะไร เพราะอะไร>
นอกขอบเขต: <สิ่งที่เห็นระหว่างทาง บรรทัดเดียวต่อเรื่อง>
```

  Screenshots go to the scratchpad at `scale: 0.5`; name only the ones that show a fault.
- **Learn the project.** How to open the app, where the test login lives, which screens belong to one family and faults
  that came back go in this project's Claude memory (`tester-notes.md`), never in the repo and never the login itself.
  Read it before each request.
- At ~300k tokens (4d): finish the request in hand, bring `tester-notes.md` up to date, and say in the report that the next
  request should start a fresh tester. The sender then retitles this one `tester-<project> (old)` and starts it.
