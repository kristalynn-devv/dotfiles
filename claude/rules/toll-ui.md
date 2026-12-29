---
paths:
  - "**/components/toll/**"
  - "**/pages/toll/**"
  - "**/layouts/toll*.vue"
---

# Toll screens

Reasons and the user's words: tlt-ops memory, notes `toll-*`. POS = `/toll/pos`, `/toll/display` and components only they use.

**Every toll screen**
- daisyUI component and its modifiers first; custom CSS only where daisy has none, and say so. One design per repeated part.
- No phone layouts. Check POS at 1920×1080; back office at 1920, 1280, 1024.
- Name a booth by name, never by code, outside its own settings page. Printed shift slips, SAP data and the bills export keep it.
- Never show a raw id.
- ⓘ goes through `TollHint`: the icon always shows, its text opens while pointed at.
- Words printed on the receipt and the SAP journal remark are locked: change them only on an exact order.

**Back office**
- Says "ค่าผ่าน". Controls are medium size; buttons inside tables and right-side dialogs are `btn-sm`.
- Forms, details and imports open with `TollModal layout="side"`; short confirmations stay centred.
- Two options → `toggle`; three or more → choice buttons.
- Tooltip = daisy `tooltip` + `data-tip`, never `title=`; wrap inputs and disabled buttons in a span; icon buttons keep `aria-label`.

**POS**
- Says "ค่าบริการพื้นที่". Keeps its own sizes; do not restyle unless asked.
- No tooltips: a locked button is `aria-disabled` + `pointer-events-auto` and shows a toast when tapped.
- Window footer buttons use `TollPosButton`; widths are set only in `TollPosActions`.
- Every warning strip goes into `#toll-kiosk-notice` in the header.
