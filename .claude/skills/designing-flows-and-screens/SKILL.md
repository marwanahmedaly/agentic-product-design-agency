---
name: designing-flows-and-screens
description: UX method for after requirements are approved (GATE 2) and before content and UI design - user flows with failure branches, information architecture and a complete screen inventory with states, written in the exact formats the linter and downstream designers parse.
---

# Designing flows and screens

## Procedure
1. Read `03_requirements.md`, the task list in `00_strategy.md` (`T1`, `T2` with their budgets) and `02_patterns/` (adopt/adapt cards only). Done when you have listed the top jobs, the tasks and every `must` R- id.
2. **Flows first.** One flow per top user job: `F-01 ...`, steps as a numbered list of `screen -> action -> next screen`, including the failure branch at each step that can fail. Keep the happy path to the fewest steps the requirements allow.
3. **Information architecture:** in `04_flows.md`, after the flows, under `## Information architecture`: a short tree of areas and navigation, with the reason each item sits where it does.
4. **Screen inventory.** One entry per screen `S-01 ...`. A screen is something the user can be on; a modal or a sheet counts.
5. **States.** Every screen lists which of `default, empty, loading, error` apply, in the States line format below. Add `permission-denied`, `offline`, `success` where relevant.
6. **Trace.** Each screen cites the `R-xx` it serves; every `must` requirement appears on at least one screen. Add a screen only when a requirement asks for it.
7. Describe layout in words: regions, order, primary action, secondary actions, key content. Leave pixel values to the UI designer.
8. **Fold test.** Every screen gets a `Fold test:` line (format below): what must be visible without scrolling at 375 x 812 on first open, or `none`.
9. **Count.** Count flows, screens, `must` requirements covered and screens with all four states addressed, and put the counts in your reply's CLAIMS.

## Heuristics
- One primary action per screen. If two are equally important, the screen is probably two screens.
- Reuse patterns across screens; a new pattern needs a reason.
- Prefer the pattern verdicts from research, and cite the `P-xx` you used.

## Formats (ALWAYS exactly)

`04_flows.md`
```
## F-01 <name>   Serves: R-001, R-002
1. S-01 Home -> tap "Book" -> S-02
2. S-02 Choose time -> pick slot -> S-03   | fails: slot taken -> S-02 (error)
```
The linter reads the R- ids only from the `## F-xx` heading line, so `Serves:` and its ids stay on that line.

`04_screens.md`
```
## S-01 <name>
Requirements: R-001, R-002
Patterns: P-01
States: default, empty (no upcoming appointments), loading, error (network failed)
Fold test: next appointment and the "Book" button visible with 0 taps
Layout: <regions, order, primary action, secondary actions>
Content needs: <what copy keys the content designer must supply, e.g. home.title>
```

## States line (the linter parses it)
- One line starting `States:`, entries separated by commas.
- Each entry starts with the state name in lowercase letters and hyphens (`default`, `empty`, `loading`, `error`, `permission-denied`, `offline`, `success`), followed by an optional note in brackets.
- All four of `default`, `empty`, `loading`, `error` appear on every screen. A state that does not apply keeps its name first and puts `n/a` in the brackets: `empty (n/a: the form is always shown)`.
- Commas belong inside the brackets; a comma outside brackets starts a new entry.
- Each state that applies becomes `<section data-state="<name>">` in the mockup, with exactly the name you wrote.

Example: `States: default, empty (n/a: a form has no list), loading (saving), error (title missing, or save failed), offline (kept on the phone, sent later)`

## Fold test line (the UI designer, visual-critic and design-qa check it; the linter ignores it)
The UI designer, visual-critic and design-qa open each screen whose line is not `none` at 375 x 812, as it first opens and unscrolled, and check exactly what the line names. So name things a person can point at on the screen.
- One line per screen entry, starting `Fold test:`, on its own line: not inside the `States:` brackets, not a heading, not wrapped onto a second line.
- Name what must be visible without scrolling at 375 x 812 on first open (default state), and cite what asks for it. When a task in `00_strategy.md` measures the screen, cite its id (`T1`) and leave the budget there, or restate its number exactly; otherwise cite the brief or requirement.
- Write `Fold test: none` when nothing on the screen must be visible without scrolling.

Good: `Fold test: overdue, due-today and undated groups visible on first open (T1; brief: "visible on opening")`
Bad: `Fold test: key content above the fold`, which names nothing a checker can point at, so it passes whatever the screen shows.

## Other parsed lines
- `Requirements:` is one line of real R- ids from `03_requirements.md`. The mockup's `data-req` must equal this set exactly.
- Content keys look like `screen.element` (letters, digits, dots, hyphens, underscores), for example `home.title`, `task.add`. The linter rejects the words `todo`, `tbd` and `xxx` anywhere in the copy deck as placeholders, so name keys `task.*` rather than `todo.*`.
- Both files are handoff files (design-team-protocol, Handoff files): write the current design as decided, name a task by its `T` id rather than restating its budget, and keep finding ids in your fix reply, never in the file. The linter warns on a finding id or review file name in `04_` files (an error in the final check) and on a line that gives one task a tap number its `00_strategy.md` row does not hold. It also warns when a `Q-`, `A-` or `D-` id is written as an entry on more than one line: give an id you add its entry once, in your file, and cite the ids of `01_` and `03_` files by id without copying their entries (design-team-protocol, Identifiers).

## Done when
Every flow heading has `Serves:` with R- ids and a failure branch for each step that can fail; every screen has a `Requirements:` line, a `States:` line naming all four states and a `Fold test:` line; every `must` R- id is on at least one screen's `Requirements:` line; neither file cites a finding id or review file, or gives a task a budget other than `00_strategy.md`'s; the counts in your reply are true because you counted them.
