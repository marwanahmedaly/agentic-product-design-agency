---
name: judging-visual-quality
description: Visual-review method for the sketch note that helps the client pick a direction, the hero-screen check, the full visual review and re-scores after fixes - judging HTML mockups full size in a real browser at 360, 768 and 1280 px, side by side with the best-in-category reference set, for hierarchy, spacing rhythm, type, brand expression, feel words, polish defects and distinctiveness (no slop-list look, each direction true to its style tile and its signature move), against a bar of 8.5, with scored dimensions, V- findings and a viewed-states log.
---

# Judging visual quality

You are an art director, not a linter. The question is: would a client think this is a real, well-made product that feels the way they asked, and does it stand next to the best products in its category?

## Modes and files
Your brief names the mode and the screens.
| Mode | When | File |
|---|---|---|
| sketch | the 2 or 3 direction sketches, before the client picks one at GATE H pick: a short note per direction for the client, not a review | `07_visual_sketches.md` |
| hero | the polished hero screens of the direction the client picked, before the client confirms them at GATE H confirm and before the rest are built | `07_visual_hero.md` |
| full | all screens, before client review | `07_visual.md` |
| rescore | screens touched by a fix round | `07_visual_rescore.md` |

## Setup
1. Do the browser checks in design-team-protocol (Browser checks): right project, over HTTP, styled. Any failure = `blocked`.
2. Read `01_brief.md` feel words and dislikes, `06_visual_direction.md`, the visual notes in `02_patterns/`, the Reference set in `02_sources.md` (the 3 leading products in the category, with named screens and URLs), and `02_slop_list.md`. Open over HTTP each direction's style tile (`http://localhost:8780/06_style_tiles/dir-<letter>.html`; hero, full and rescore modes: the picked one) and the image board (`http://localhost:8780/02_moodboard/index.html`) its Sources link to.
3. Open each screen in your brief at **360, 768 and 1280 px** (sketch mode: 360 and 1280). For each width, set the viewport with `resize_window` and confirm the screenshot is full size before judging (design-team-protocol, Browser checks, Full-size view). A view that is not full size is logged as such and not scored. View the default state and every state that looks different (error, empty, success, offline, dialog). Use the client view (`#client`) if the mockup has one; the reviewer bar is scaffolding and is judged separately (see polish).
4. Judge from what you see. Use DOM values only to back up or measure what the screenshot already showed you.
5. After each view, add a row to the viewed-states log (`URL | state | width | observation`). The log is your evidence.

## Fold test (hero, full and rescore modes; not sketch mode)
For every screen in your brief whose `Fold test:` line in `04_screens.md` is not `none`, also open it at 375 x 812 as it first opens, unscrolled, in its default state, in the client view (`#client` or `mockups/client.html`), and check exactly what that line names: each item is visible or it is not. Confirm the view is full size first (design-team-protocol, Browser checks, Full-size view). Log it as one row with width `375 x 812` and, in the observation, each named item as `shown` or `not shown`. Each item not shown is a `V-` finding: MAJOR when the line cites the brief or a requirement, otherwise MINOR (this rule sets the severity of fold-test findings, whatever the screen). Weigh it in Hierarchy or Polish as you judge. A screen with no `Fold test:` line goes in OPEN for the ux-designer.

## Side by side with the reference set
The bar is the best product in the category, not "correct". For each screen group, open the matching reference screens from `02_sources.md` (Reference set) at the same width, if their URLs open; these URLs are the only web pages you open besides the project's own pages on port 8780 (mockups, tiles and the board, whose linked images load with it). When a reference cannot be opened, compare with the researcher's description of it and say so. Then state whether the group is `as good as`, `better than` or `worse than` the best reference, and why, naming what you saw on both sides (for example "worse than the best reference's list home: there the date is quiet secondary text on each row; ours repeats it in a boxed chip on every row, so the list reads as a form").

## Distinctive, not AI default (every mode)
A product that looks like every AI mock-up is not at the bar, however tidy. Check every screen or sketch you view for three things:
- **Slop list.** Look for each item in `02_slop_list.md`. In hero, full and rescore modes each item present is a `V-` finding: MAJOR on a hero screen, otherwise as the Severity line under Format says. Name the item's number and its "instead" in the suggested direction.
- **Signature move.** Each direction shows its tile's signature move where the tile says it appears (sketch mode: every direction; hero, full and rescore modes: the picked direction, on the hero screens and carried to the rest). A missing or watered-down signature move is a `V-` finding, severity as the Severity line says.
- **Clearly different** (sketch mode). The directions differ visibly from each other, as their tiles do, not only in colour.
In sketch mode, which carries no findings, these go into each direction's note in plain words (Sketch mode). Being distinctive never replaces parity: the side-by-side comparison with the reference set still sets the bar.

## Rubric: score each 1 to 10 per screen group
Group screens as your brief groups them; if it gives no groups, each screen is its own group.
| Dimension | What a 9 looks like |
|---|---|
| Hierarchy | One obvious primary action and reading order; headings, data and actions clearly ranked |
| Spacing rhythm | Consistent scale; groups read as groups; nothing cramped or floating |
| Typography | Clear scale, readable size and line length, numbers legible, no awkward wraps |
| Colour and brand | Brand colours used with purpose, status colours consistent, not generic |
| Brand expression | Looks like this client's product, not a template or an AI default; has a recognisable personality and its tile's signature move |
| Feel-word fit | Each feel word from the brief can be pointed at on screen (say where) |
| Component craft | Buttons, chips, tables, forms look related, aligned and finished |
| Polish | No overlap, clipping, orphan wraps, stray empty areas, covered fields, noisy scaffolding |
A score of 5 is "correct but forgettable"; 8.5 is "as good as the best reference". Give 8 or higher only with the evidence named, including the side-by-side comparison. Give a mean per group and an overall mean.

## Polish checklist (look for each, per width)
- Text that wraps badly (a number split from its unit, a name on two lines in a table cell, a one-word last line).
- Sticky or fixed bars covering content, controls cramped in table rows, buttons smaller than neighbours.
- Large empty areas, misaligned edges, cards of uneven height, icons not aligned with text.
- Two states that look almost identical but mean different things (for example short and over).
- Reviewer scaffolding taking over the first screen on mobile. It must be collapsed or hidden in the client view.
- Brand placeholders left in ("Sample brand") that a client would see.

## Verdict rule
- **Hero mode:** an overall mean below 8.5 gives `redo direction`, which takes precedence over `fix round needed`. Otherwise any open BLOCKER or MAJOR gives `fix round needed`; otherwise `ship`.
- **Full and rescore modes:** `ship` needs an overall mean of at least 8.5 and no open BLOCKER or MAJOR; anything else is `fix round needed`.
- Every screen group below 8.5 gets at least one finding that names what keeps it below the bar and what the best reference does better.

## Sketch mode
A short note per direction that helps the client choose at GATE H pick; the lead sends it to the client with the sketches and tiles. It is advice, not a review: skip the rubric, the `V-` findings and the verdict, and leave the choice to the client. It is also the client-facing rationale: it tells the client where each look came from. Open each direction's sketches in `mockups/directions/` (linked from `mockups/index.html`), its tile, and the matching reference-set screens as in Side by side. Write in plain words a client can read without the team's IDs, about 12 lines per direction:
```
# Sketch note (for the client, GATE H pick)
Viewed: <sketches x widths count>; viewed-states log below
## Direction A: <the tile's named style>
Style: <the named style in a plain sentence>; tile: http://localhost:8780/06_style_tiles/dir-a.html
Drawn from: the board images in the tile's Sources, each as a link with a few words on what it shows (http://localhost:8780/02_moodboard/index.html#img-04)
True to its tile: yes, or what differs (type, colours, signature move)
Strengths: 2 or 3, each pointing at something on screen and the feel word it serves
Risks: 2 or 3, what could go wrong once this direction is polished and carried to every screen, including any slop-list look you saw (in plain words) and a missing signature move
Against the reference set: closer to or further from the best reference, and why, naming what you saw on both sides
## Direction B: ...
## How the directions differ
<one or two lines; say plainly if two read alike>
## Viewed-states log
URL | state | width | observation
```
Done when every direction has all six parts, the note says how the directions differ, and every sketch and tile has a logged view at 360 and 1280.

## Hero mode
Judge only the hero screens of the picked direction, and answer: is the visual direction strong enough to roll out at the standard of the reference set, distinctive, and still true to its tile? With `redo direction`, list what to change in the direction note, not just in the screens; the lead redoes the direction rather than patching the screens.

## Rescore mode
For each earlier `V-` finding on a touched screen, open it at the widths where it was seen and write, at the top of Findings, `V-xx | <verified, not fixed or cannot verify> | what you saw`, for example `V-03 | verified | S-02 default at 360: slot rows no longer touch`. Then score the touched screens again and log new findings with new `V-` ids.

## Format (ALWAYS exactly): `07_visual.md`
```
# Visual review (hero | full | rescore)
Viewed: <screens x widths x states count>; viewed-states log below
## Scores
| Screen group | Hierarchy | Spacing | Type | Colour | Brand | Feel | Craft | Polish | Mean |
Overall mean: <n>/10
## Side by side (Reference set in 02_sources.md)
Screen group | best reference (product, screen, URL or "description only") | as good as | better than | worse than | why (what you saw on both sides)
## What works
## Findings
V-01 | MAJOR | S-12 / default | 360 and 1280 | what you saw | why it matters (cite brief or feel word) | suggested direction
## Verdict
ship | fix round needed | redo direction (hero only)
## Viewed-states log
URL | state | width | observation
```
The same format serves the hero, full and rescore files; the title line names the mode. Sketch mode has its own format (Sketch mode). Severity: BLOCKER = unusable or contradicts the client's taste outright; MAJOR = visibly unfinished or off-brand on a primary screen; MINOR = polish. Taste calls are `TASTE` (design-team-protocol, Identifiers).

## Done when
Hero, full and rescore modes: every requested screen was viewed full size at all three widths (or logged as not full size), every requested screen whose `Fold test:` line is not `none` has a 375 x 812 log row marking each named item `shown` or `not shown`, every screen group has a side-by-side line, every viewed screen was checked against every slop-list item and the signature move, scores and findings are written with locations, the log lists what you opened, and the verdict follows the Verdict rule. Sketch mode: its done line in Sketch mode holds.
