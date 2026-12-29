---
name: rules-review
description: Find what the user still has to repeat - corrections, "ทำไม…", "จดไว้", the same instruction twice - across recent sessions, check whether a rule or note already covers it, and propose one change each for the user to confirm. Use weekly (scheduled), and when the user says they keep having to say the same thing (บอกบ่อยๆ, ต้องให้บอกตลอด, ทบทวนกฎ, /rules-review).
---

# Rules review

Goal: the user says a thing once. Read-only until they confirm (the wikis in step 4 excepted).

1. **Collect**: `python3 ~/.claude/skills/rules-review/corrections.py --days 7` lists the user's own short messages that look
   like corrections, by project. It matches words, so drop plain questions about data and one-off requests.
2. **Group** what is left by idea, not by wording. Keep a group only when it came up twice or more, counting earlier weeks
   (`--days 60`, and the dates in the notes).
3. **Look for the rule**: `~/.claude/CLAUDE.md` and its full text in skill `work-rules`, the skills in `~/dotfiles/skills/`, the project's memory folder. Then say which it is:
   - no rule → propose one line, and where it goes;
   - a rule that was not followed → rewording it won't help: propose where it gets checked (a skill's checklist, a test, a hook);
   - a rule out of reach (a note in another folder's memory, a project moved, a line nobody loads) → propose the move;
   - a rule the user has since overridden → propose the change or removal.
4. **Stale notes**: memory lines that name a path, branch, command or date that no longer holds. List them; delete nothing.
   **Wikis**: for each folder in `~/WORK/advisor/wiki/`, `python3 ~/.claude/skills/llm-wiki/wiki_stale.py <project> --days 7`.
   Correct the pages it lists by skill `llm-wiki` › stale, one subagent per wiki, commit there by path, no push. This needs no
   confirmation, since it decides nothing new; a new decision with a why worth keeping goes on a page, screen details do not.
   One line in the report: pages corrected, pages left.
5. **Report in Thai**, short: at most five proposals, most repeated first, each with the user's words and dates, the cause and the
   exact line. Numbered, so the user can answer with numbers. Nothing repeated → say so in one line and stop.
6. **After the user confirms**, and only the numbers they name: edit, put their words and the date in `RULES-HISTORY.md` or the note's
   **Why**, commit in `~/dotfiles`; push only on the word. The remote is public: no people's data, hosts or customer names.
