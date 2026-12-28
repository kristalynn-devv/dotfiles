---
name: ui-rules
description: The user's rules for any UI or wording change, every project - missing values, antd tokens, naming, humanizer, format examples, sister screens, autocomplete fields - and the checklist to run on screenshots before saying a screen is done. Load before changing a screen, a component, a label or any text a user reads, and pass the matching lines to a builder that does.
---

# UI rules

12. **No "—" as a placeholder for a missing value.** Hide a column that can't be known; say a single missing value in words
    or leave the cell empty. An existing "—" changes only when the screen is worked on or asked.

12a. **antd is restyled through its tokens, never CSS or inline style.** A colour, fill, border, radius, shadow, font
    size/weight or padding antd sizes goes in the theme's component tokens, or a scoped `ConfigProvider theme={{
    components: {…} }}` when one place differs (it wraps a Tooltip/Dropdown, never sits between it and its trigger). Look
    the token up first (`node_modules/antd/es/<component>/style/token.js`, antd MCP `antd_token`). CSS only where antd has
    no token (say why in a comment) or for the project's own layout.

12b. **A name says what the thing does and the rule it follows** (menus, tabs, headings, buttons, fields). Read the code and
    rules behind it, then name it for what it does to the user's work: a profile that makes the flat price apply only to
    the chosen wheel counts is named for that, not "แบบเหมาตามล้อ". A rename sweeps every place the old name shows.

12c. **Every wording change goes through skill `humanizer`** before it goes in: UI copy, hints, toasts, errors, labels, docs
    a user reads. Subagents and briefs that change wording too.

12d. **A field or template whose format is easy to get wrong carries an example**, beside the field and in the refusal:
    import templates, upload sheets, dates (name the calendar, e.g. `17/12/2569` วัน/เดือน/ปี พ.ศ.), codes, numbers with a
    set shape (stall, quotation, round). A sample row in a template sits where the import does not read it.

12e. **A layout fix covers the whole family of screens, checked before it is handed over.** List every dialog/screen of the
    same kind (grep the shared component and hand-set sizes), fix the same fault in all of them in the same round, and look
    at each on the real screen in every state. Buttons: same size, one row, divided evenly, no lone button on its own row.
    One another session is editing → name it as not checked.

12f. **A field that picks from a list is an autocomplete, not a dropdown.** A tap opens the whole list, typing any part of a
    name filters it, a tap or Enter picks. One shared component per project. It saves only a value from the list, unless
    the field also takes free text. Works by touch and keyboard. Not covered: a choice between two (toggle), a few options
    already shown as buttons, action menus. An existing dropdown changes when asked, or when its screen is worked on.

# Before designing

A new layout, control, animation, font or size, and any set of options to choose from: look at how the project already does it, then
at an official guideline or how comparable products do it (Working rules 2b), before drawing. Name the source beside each option.

**Show it before building it.** A new layout or flow, or a choice of look: a clickable mock first, and wait for the pick before
touching app code. A small fix to an existing screen skips this. When the work is done, offer the running screen to try. In a
run-to-the-end list nobody is asked mid-run: take the pick and show it in the end report.

# Look before showing

Run this on screenshots of the real app before saying a screen is done, and again after every fix. In the order the user has
had to repeat them. A script measures 1, 2 and 5; the rest are judged by opening each picture. Passing the measurements alone
is not a pass: they have been green while the picture looked wrong.

1. **Same size as its siblings, and not too big.** A button, field or card takes the height of the ones beside it and on
   sister screens.
2. **Lines up.** Text in one row sits on one centre line; stacked rows share their columns (name, tag, amount); a field is as
   wide as the grid above and below it. Compare left edge, right edge and vertical centre.
3. **Even gaps, nothing scattered.** The spacing of other panels. After removing a box or border, look at the gaps again.
4. **One font size per kind** of text and number.
5. **Nothing falls off or pushes the page down**: amounts of 10,000+, long names, alerts, tables inside a card. A name wraps,
   it is never cut.
6. **Width follows content**: no wide column for short data or the reverse, no big empty area on one side.
7. **Quiet**: no extra frame, colour, glow or helper text, and no control that repeats what the screen already shows. "Too
   prominent" means lighter border or smaller text, not a narrower field.
8. **The whole family** (12e): the same block on other screens gets the same fix in the same round.
9. **An icon keeps its meaning**: grep what it already means in the app before using it.
10. **Order and numbering hold with mixed data**: several groups, items added alternately.
11. **Every variant and condition of the screen**, listed before starting, each opened or named as not checked. The user should
    not have to ask whether it is complete.

**Test data**: two or more groups, long and short names, amounts of 10,000+, every text size and width the app supports. The
project's own memory or docs add its screen sizes and components: read them first. The report says which screens and states were
looked at. A builder's or subagent's word is not a look: open the pictures.
