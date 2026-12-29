# Workflow: plan → build

**The planning side decides, the build side acts. Never swap roles, never skip a step.** Any skill can plan
(`mattpocock-skills:wayfinder` fits when a map exists); every code change is built through skill `implement`.

## Choosing a path

Anything that isn't a quick question, check in this order:

0. **Asked to run a list to the end** ("รันให้จบ", "ทำให้หมด", "autopilot") → the whole list in blocking order, no stop
   between items. A question mid-run → pick or park it, log it in `HANDOFF.md`, go on; questions reach the user once, in
   the end-of-run report. With a map, wayfinder is not called between tickets and its stop after one ticket is ignored.
1. **An open wayfinder map** in the project or a related sibling repo (`.scratch/<effort>/map.md`, or a `wayfinder:map`
   issue on the tracker `docs/agents/issue-tracker.md` names) → wayfinder in Work mode, one ticket at a time.
   `.wayfinder/` is a finished map: read its decisions, don't work it.
2. **Bigger than one session, unclear how, or several open questions** → plan first, no code (wayfinder Chart mode or a
   better-fitting planner).
3. **Clear what to change and where** → build through `implement`, in this session.

Unsure between 2 and 3 → plan first, then ask the user one question.

## The dividing line

- Planning gives decisions and a buildable spec, kept in the map and its tickets; its only code is throwaway prototypes.
  Wanting to start writing = the edge of the map: stop and hand off.
- Building gives running code, kept in `HANDOFF.md` + diff. A question it can't answer goes back to the caller (a planner
  → a ticket there; the user → ask) with options and a pick, never a guess. Verified work stays; resume from the same
  step. In a run-to-the-end list nobody is asked mid-run.

## Handoff

The map is done when nothing is left to decide: say so, summarize the spec from "Decisions so far" for the build side, and
close the map as the record of why. Build continuity lives in `HANDOFF.md`. One fully decided slice may go early; say which.

## Build steps and missing plugins

Load skill `build-steps` before new tests, a bug that doesn't yield at first look, UI work, a new boundary or module
reshape, a review, a merge conflict, a prototype, docs research, a step only a person can take, or when a plugin these
rules name is missing. A typo fix loads none of it.

`wayfinder` starts only when the user types `/mattpocock-skills:wayfinder`; Claude cannot call it. It fits → say so and ask for that,
or plan in the conversation, one open question at a time.
