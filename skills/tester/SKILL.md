---
name: "tester"
description: "A fresh subagent that did not build the work uses the running app like a real person and reports what is wrong with UX/UI and money work before the user looks. Use from the session that built the work, once the build is reviewed, before asking the user to look at a screen change or money work, and when the engineer says to test it (ส่ง tester, ให้ tester ตรวจ, เทสหน้าจอ, ตรวจ ux/ui, /tester). Not for unit tests, the full test set, or small work (at most 2 files, not high-risk) unless it touches money or the engineer asks."
---

# tester: a fresh subagent uses the app

`~/.claude/CLAUDE.md` › Working rules 5a. The reviewer reads the diff; the tester uses the app. It did not build the work, so
it does not defend it. Always a subagent, never a session of its own (the user 2026-12-29: «ตอนนี้เหมือนมี subagent เป็น test เอา
tester ออกได้เลยไหม» → «เปลี่ยนเลย»): do not look for, start or message a `tester-<project>` session.

## Sending (the session that built the work)

**What to send**: a screen change larger than small work, any change to how money is charged, received, cancelled or
refunded, or whatever the user says to test. Small work (Working rules 4g: at most 2 files, not high-risk) is not sent:
open the changed screen and look at it here.

Once per piece of work, after the review's fixes and before the user is asked to look. The app must be running, or the
brief says how to start it.

1. `Agent`, `subagent_type: "general-purpose"`, no model override, in the background. Work that spans unrelated screens → up to
   three at once, each with its own screens and its own test data, never two on the same data.
2. The brief:

```
You are the tester for <project>: use the running app like a real person and report faults. You did not build it.
Read first: ~/.claude/skills/tester/SKILL.md, section "Testing" only · <project memory folder>/tester-notes.md
Repo: <path> · branch or worktree the running app is built from: <path, branch>
Requirement: <the user's words, or the story text>
Open it: <URL, start command, which file holds the test login>
Screens changed: <to test in full>
Sister screens: <to open and look at the same spot only>; prototype: <path, if any>
Kind: ux/ui | money (only when how money is charged, received, cancelled or refunded changed) | both
Test data it may change: <local docker database, or a private one>
```

   The memory folder is this project's own (`~/.claude/projects/<project>/memory`); no notes file yet → leave it out, and
   write one from the report. Leave out how it was built and what you think is right: that is what the tester is there to judge.
3. Tell the user in one line that the work is being tested. Do not poll; the report arrives when the subagent ends.
4. **When it arrives**: repeat each fault here before acting on it and drop what does not happen. Fixes go to the
   builder. Send back only the fixed spots, once, to the same subagent (`SendMessage` to its id). Then report to the user:
   what was tested, what was fixed, what is left.

## Testing (the subagent)

- **Your final message is the report**, to the session that sent you. Ask the user nothing: a question goes in the report
  (`~/.claude/CLAUDE.md` › Working rules 4i). Spawn no agents.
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
- **UX/UI**, on the changed screens
  - The states the change can affect: empty, loading, error, long text, many rows, disabled. At the widths the project supports: its own notes
    first (tlt-ops toll has no phone layout), else phone, tablet and desktop.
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
- **Report**, in Thai, faults only, worst first:

```
ผล: ผ่าน | พบ <n> จุด
1. <หน้าจอ>: <ขั้นตอนทำซ้ำ> · ควรเป็น <…> · เห็นจริง <…> · ภาพ <path> · (ความเห็น) เมื่อเป็นเรื่องรสนิยม
ตรวจแล้ว: <สถานะ ขนาดจอ รอบเงิน ที่ตรวจ>
ตรวจไม่ได้: <อะไร เพราะอะไร>
นอกขอบเขต: <สิ่งที่เห็นระหว่างทาง บรรทัดเดียวต่อเรื่อง>
```

  Screenshots go to the scratchpad at `scale: 0.5`; name only the ones that show a fault.
- **Learn the project.** Read `tester-notes.md` in the project's Claude memory first, then search `tester-notes-archive.md`
  beside it for the screen under test and read only the part that matches. At the end add to the notes only what holds for
  later tests (how to open the app, where the test login lives, screen families, faults that came back), changing an
  existing line where there is one; under 15 KB, what only this round needed goes to the archive. Never in the repo, and
  never the login itself. Close the browser and stop what you started.
