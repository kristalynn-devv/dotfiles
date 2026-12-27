---
name: ui-rules
description: The user's rules for any UI or wording change, every project - missing values, antd tokens, naming, humanizer, format examples, sister screens, autocomplete fields. Load before changing a screen, a component, a label or any text a user reads, and pass the matching lines to a builder that does.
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
