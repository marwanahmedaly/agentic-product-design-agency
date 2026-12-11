---
name: building-html-mockups
description: UI build method for after flows, screen inventory and copy deck exist, and for UI fix rounds - 2 or 3 quick visual-direction sketches built from the visual-designer's style tiles, free of every slop-list look, and a clickable hero flow for GATE H pick, then design-system tokens and self-contained, accessible, clickable HTML/SVG mockups (polished hero screens of the picked direction first, for GATE H confirm, then one file per screen with all states) that pass the design linter, each stage ending with a full-size browser self-check, and finally the developer spec (`12_dev_spec.md`) engineers build from.
---

# Building HTML mockups

## Stages and order of work
Your brief names the stage; the lead's playbook uses the same five names.
1. **Directions** (before GATE H pick). Each direction starts from the visual-designer's style tile with the same letter (`06_style_tiles/dir-a.html` for Direction A): open each tile over HTTP and read `02_slop_list.md`, the Reference set in `02_sources.md` and the visual notes in `02_patterns/`. The tile already holds the direction's named style, type, colours, components, signature move and its board sources, so point to the tile rather than repeating them. Write `06_visual_direction.md` with 2 or 3 directions (`Direction A`, `B`, `C`). Per direction: a link to its tile, the layout idea and motion the sketch adds, one line per client feel word saying where it shows on screen, and which reference-set screen it means to match or beat, and how. End with your recommendation and why.
   - **Built from the tile.** Each sketch uses its tile's type, colours and signature move, and shows the signature move on the hero screen. Every sketch avoids every item in `02_slop_list.md`; where a slop item would be the easy choice, take the item's "instead".
   - Sketch each direction quickly on the same 1 or 2 hero screens the lead names, in `mockups/directions/<letter>/`: real copy and realistic sample data, no polish, default state only. The first set uses `a`, `b`, `c`; a later set (new directions after a redo or at the client's request) uses the next unused letters your brief names (`d`, `e`, ...), so earlier sketches stay as they are. The folder keeps sketches out of the linter, which reads only `mockups/S-*.html`.
   - Make the hero flow the lead names clickable end to end, every step linked by in-product controls, in your recommended direction's folder. Sketch fidelity is enough.
   - Link every direction and the hero flow from `mockups/index.html`, labelled Direction A, B, C (or the letters your brief names), because the client opens that page at GATE H pick.
   - Done when every direction has its tile link, its sketches and every feel-word line, no sketch shows a slop-list item, the hero flow clicks through, and the self-check is logged. Stop and reply; the visual-critic writes a sketch note on each direction, and the client picks one at GATE H pick.
2. **Hero** (after GATE H pick). Polish only the direction the client picked; write the pick at the top of `06_visual_direction.md` as a decision ("Direction B, picked by the client at GATE H pick"), citing no sketch note or finding id since the file is a handoff file (design-team-protocol, Handoff files), and leave the other directions as they are for the record. Name the picked tile (and the brand option from `06_brand.md` the client chose, if there was a brand step) beside the pick. Define tokens and components from the picked tile: its colours, type and shapes become the token values, adjusted only where contrast or `--tap-min` requires it (formats below; done when the linter shows no `tokens.json` or `tokens.css` errors). Add a **Token rationale** to `06_visual_direction.md`: one line per token group saying where it comes from in the tile and what it does, naming tokens, never their values (design-team-protocol, Handoff files). Build the hero screens and the hero flow's other steps as finished `mockups/S-xx.html` files with every state, no placeholder brand, and `mockups/index.html` linking them (keep a link to the directions). Run the linter: done when your hero files and tokens have 0 errors (`no mockup file for S-xx` errors for screens not built yet are expected). Self-check, then stop and reply; the visual-critic scores the hero (hero mode), design-qa walks the hero flow, and then the client confirms the polished hero at GATE H confirm.
   After a `redo direction` verdict the lead sends you back to stage 1 with the critic's direction note: answer it with new directions, not with patches.
3. **Remaining screens,** built after GATE H confirm from the confirmed look. Done when the linter reports 0 errors and the self-check is logged.
4. **Fix round** (see Fix rounds).
5. **Dev spec,** after the last fix round and before the blind test: write `12_dev_spec.md` (see Developer spec). It changes no screen, so it needs no browser self-check. Done when the Developer spec done line holds and the linter shows 0 errors and no warning naming `12_dev_spec.md`.

## Output layout
```
06_visual_direction.md       the directions (each pointing to its tile), the client's pick and its tile, and the token rationale
mockups/directions/<letter>/ quick direction sketches and the clickable hero flow (for GATE H pick; not linted)
design-system/tokens.json    colors, spacing, type scale, radius, tap target, and the contrast pairs to verify
design-system/tokens.css     the same tokens as CSS custom properties (:root { --color-text: ... })
design-system/components.md  one line per reusable component and when to use it
mockups/index.html           links to every screen
mockups/S-01.html ...        one file per screen
mockups/assets/*.svg         inline-able icons/illustrations you draw yourself
12_dev_spec.md               the developer spec (dev-spec stage)
```

## Page skeleton
A screen that passes the linter, for a deck with these rows:
```
| home.title | Your tasks | h1 |
| home.add | Add task | button |
| home.empty | No tasks yet. Add your first one. | empty state |
| home.loading | Loading your tasks | loading |
| home.error | Your tasks did not load. Check your connection and try again. | error |
```
and a `04_screens.md` entry `## S-01 Home` with `Requirements: R-001, R-002` and `States: default, empty (no tasks), loading, error (load failed)`:
```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Home</title>
<link rel="stylesheet" href="../design-system/tokens.css">
</head>
<body data-screen="S-01" data-req="R-001 R-002">
<!-- uses P-02 -->
<div class="review-bar">
  <a href="#state-default">default</a> <a href="#state-empty">empty</a>
  <a href="#state-loading">loading</a> <a href="#state-error">error</a>
</div>
<section data-state="default" id="state-default"><main>
  <h1 data-copy="home.title">Your tasks</h1>
  <a class="btn" href="S-02.html" data-copy="home.add">Add task</a>
</main></section>
<section data-state="empty" id="state-empty"><main>
  <h1 data-copy="home.title">Your tasks</h1>
  <p data-copy="home.empty">No tasks yet. Add your first one.</p>
</main></section>
<section data-state="loading" id="state-loading"><main>
  <h1 data-copy="home.title">Your tasks</h1>
  <p aria-live="polite" data-copy="home.loading">Loading your tasks</p>
</main></section>
<section data-state="error" id="state-error"><main>
  <h1 data-copy="home.title">Your tasks</h1>
  <p role="alert" data-copy="home.error">Your tasks did not load. Check your connection and try again.</p>
</main></section>
</body>
</html>
```

## Rules the linter enforces (all MUST)
1. **Self-contained:** no `http://`, `https://` or `//` address in the `src` or `href` of `link`, `script`, `img`, `source` or `iframe`; no external fonts or CDNs. Navigation `<a href>` between screens is relative (`S-02.html`).
2. `<html lang>`, a `<title>`, `<meta name="viewport">`.
3. **Every state section has exactly one `<main>` and exactly one level-1 heading** (`<h1>` or `role="heading" aria-level="1"`), because hidden states are reached on their own. Put the level-1 heading inside each state section and none outside: a level-1 heading outside the sections (for example a wordmark marked up as `<h1>`) counts against every state. A page with no state sections has one `<h1>` and one `<main>`.
4. `<body data-screen="S-01" data-req="R-001 R-002">`: `data-screen` equals the file name, and `data-req` holds exactly the R- ids on that screen's `Requirements:` line in `04_screens.md`.
5. **States as sections:** `<section data-state="default" id="state-default">`, and one for each other state the screen lists, named exactly as on its `States:` line (states marked `n/a` need no section). Show non-default states with a visible toolbar of links (`#state-empty`) so a reviewer can reach each one without JavaScript.
6. **Copy by key:** every visible product string element carries `data-copy="key"` and its text equals the deck's text for that key exactly. A string with a `{variable}` keeps the `{variable}` in the markup. When the deck has an `ar` column, every keyed element also carries `data-ar` equal to the deck's Arabic text. The reviewer bar is scaffolding and needs no keys.
7. Every `<img>` has `alt` (empty only if decorative); every form control has an associated `<label>` or `aria-label`; buttons and links have text or `aria-label`; no `tabindex` greater than 0.
8. **Colours only from tokens** (`var(--color-...)`): no hex, `rgb()` or `hsl()` colour in a `style` attribute or a `<style>` block. The `<style>` check flags any `#` followed by 3 or more hex letters, so an id selector such as `#add-task` or `#face` fails too; select by class in `<style>`. Every pair in `tokens.json -> pairs` must meet WCAG AA (4.5:1 normal text, 3:1 large text and UI components); the linter computes it.
9. **No ARIA widget roles on links.** Never put `role=radio|checkbox|radiogroup|switch` on an `<a>`. Use a real `<input>` with a `<label>`, or a plain link with `aria-current`.
10. **Scripts:** small inline `<script>` only (no `src`). Allowed: ticking rows and updating counts, showing a state, toggling the client view. Forbidden: network calls, `localStorage`/`sessionStorage`/cookies, `eval`, rewriting the URL. The linter matches these words anywhere in a script, comments and variable names included: `fetch`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `sendBeacon`, `localStorage`, `sessionStorage`, `indexedDB`, `importScripts`, `eval`, `import(`, `document.cookie`, and assignments to `location.href`, `location.search`, `location.assign`, `location.replace`. Every state must still be reachable with plain `#state-...` links.
11. `mockups/index.html` exists and every screen in `04_screens.md` has its `mockups/S-xx.html`.

## Rules reviewers check (the linter cannot)
- Interactive targets at least `--tap-min` (44px by default). Visible focus style defined.
- Responsive: works at 360px and 1280px without horizontal scroll.

## Make flows completable by clicking
A reviewer must be able to finish each flow in `04_flows.md` with controls a real user would use. Ticks must change the count, "Confirm" must lead to the next state, a closed-day or success state must be reachable from the product, not only from the reviewer bar. Keep the reviewer bar for failure and edge states. If a step cannot be made clickable, say so in OPEN.

## Self-check in the browser (every stage, before you reply)
You see your own work before anyone else does, so the reviewers find taste and edge cases rather than things you could have seen yourself.
1. Do the browser checks in design-team-protocol (Browser checks), including the full-size view. If they fail, finish your files and the linter, then reply `blocked` and say the self-check was not done.
2. Open every screen and state you built or changed this stage at 360 and at 1280, the phone and desktop widths the reviewers judge at, each at the full height design-team-protocol gives for that width (Browser checks, Full-size view). For every one of those screens whose `Fold test:` line in `04_screens.md` is not `none`, also open it at 375 x 812 as it first opens, unscrolled, in the client view (`#client` or `mockups/client.html`), and check exactly what that line names: each item is visible or it is not. A screen with no `Fold test:` line goes in OPEN for the ux-designer. Confirm each screenshot is full size, then look at it: hierarchy, spacing, wraps, overlap, covered fields, empty areas, scaffolding on the first screen, and whether it holds up next to the reference set.
3. Fix what you see, re-run the linter, and look again.
4. Log each view in `workspace/.scratch/ui-designer/self-check.md` as `URL | state | width | what you saw | fixed?`, and put `self_checked=<views logged>/<views required>` in CLAIMS.
Done when every screen and state you built or changed has a logged view at 360 and one at 1280, and every one of those screens whose `Fold test:` line is not `none` has a logged view at 375 x 812 that says, for each item the line names, whether it showed.

## Fix rounds
- Fix what the listed findings require. When several findings share one underlying cause (one layout shell, one stylesheet rule, one component), fix the cause once and say so on each of those findings' lines (`same cause as V-12: <the cause>`). Add nothing the findings do not ask for.
- Self-check every screen the change reaches, including screens that share a stylesheet rule you changed, so a shared fix does not break a neighbour.
- Reply per finding `ID | file | exact change | check | status` (design-team-protocol, Truthfulness). The status is `fixed (seen: <screen> <state> <width>)` only when you saw it fixed in the browser; otherwise it is `changed, not verified`.
- The finding id belongs in that reply line. In `06_visual_direction.md`, `design-system/components.md` and `12_dev_spec.md`, write only the corrected decision (design-team-protocol, Handoff files).

## Developer spec (`12_dev_spec.md`)
The client's engineers build from this file, and the blind-test reader reads it as one of them would. It answers "what exactly does this do, and when?" in one place, so nobody has to reconstruct behaviour from the mockups. Write it from the finished work: `design-system/`, `04_screens.md`, `04_flows.md`, `05_content.md`, `03_requirements.md` and your mockups as built.
- **Final decisions only.** Each entry states what the product does, sourced to `R-`, `S-` or `F-` ids. The history of why stays in the reviews and the change log, so cite no finding id and no review file; the linter's pattern also catches `07_a11y.md` and `08_user_test_kit.md` (design-team-protocol, Handoff files).
- **Point, do not copy.** Name tokens (`--color-danger`, `--space-3`), never their values; name copy keys (`task.save_error`), never their text; name a task by its id (`T2`), never its budget. `design-system/`, `05_content.md` and `00_strategy.md` stay the single source of each.
- **Unknowns stay visible.** A behaviour nobody decided (for example what the Android back gesture does on an open sheet) is written `open: Q-xx`, never filled with a guess; number the `Q-`, write its entry and name it in OPEN as design-team-protocol (Identifiers) says. Questions defined in other files are cited by id, not copied.

Template (keep the six sections, in this order):
```
# Developer spec
Read with: design-system/tokens.json, design-system/tokens.css, design-system/components.md, 05_content.md, 04_flows.md, 04_screens.md, mockups/
## Screens
### S-01 Home (R-001, R-002)
default: <what shows> | when: <what puts the screen here>
empty: <what shows, copy key> | when: the list has no tasks
loading: ... | when: ...
error: <what shows, copy key> | when: <trigger> | recovery: <control, copy key, what it does>
## Components
### <component name, as in components.md>
States: <state>: <tokens> | when: <trigger>   (one line per state, including error and disabled)
Behaviour: <tap, long press, swipe, keyboard; what it never does>
## Interaction and motion
<rule> | <duration or easing token> | reduced motion: <what replaces it> | source: S-xx, F-xx or R-xxx
## Edge cases and error handling
<case> -> <what the product does, copy key> | source: F-xx failure branch or R-xxx
## Platform notes
iPhone: <safe areas, back swipe, keyboard, haptics> | source
Android: <system back, edge-to-edge, keyboard resize> | source
## Accessibility behaviour
<focus order, what a screen reader announces and when, target size, text scaling, reduced motion> | source
```
A filled line: `error: banner with task.save_error and a Retry button (task.retry) | when: saving fails | recovery: Retry sends again; the typed title stays in the field (R-012, F-02)`.

Done when every screen in `04_screens.md` has a line for each of its states with its trigger, every component in `components.md` has its states with token names, every failure branch in `04_flows.md` appears under Edge cases, and a read-back finds no token value, copy text, task budget, finding id or review file name in the file.

## Client view
The reviewer bar (state links, sample-data notes) is scaffolding. Collapse it by default behind one small "Review" button, and hide it entirely when the page is opened with `#client` or from `mockups/client.html`, which links the same screens with the bar hidden. The first screen a client sees must show the product, not the scaffolding, at 360px and at 1280px.

## Craft heuristics
- Give the product a recognisable identity (colour use, shape, type, an icon style, a real-looking wordmark), not just correct components, carrying the picked tile's signature move. A generic form is a MAJOR finding for the visual-critic, and so is any `02_slop_list.md` item on a hero screen.
- Numbers never split from their unit; table cells do not wrap names awkwardly; sticky bars never cover fields (reserve space); a row control is never cramped.
- Establish the system first (type scale, spacing scale, 2 to 3 brand colors plus neutrals, states), then build screens from it. Consistency beats novelty.
- Prefer the adopted patterns; cite them in an HTML comment: `<!-- uses P-02 -->`.
- Realistic sample data (names, dates, amounts) that matches the client's domain; no "Lorem ipsum", no "User 1".
- Draw simple SVG icons yourself; keep to one stroke width.
- Fonts: put the tile's (or brand option's) intended face first in the font stack, followed by its fallback stack, and embed no font (rule 1). The mockup then renders in the fallback; say so in the token rationale and in the reviewer bar, so nobody judges the intended face from a system font.
- Keep markup semantic: `header, nav, main, footer, section, button, label`.

## Tokens format (`tokens.json`)
```json
{"colors": {"text": "#1a1a2e", "bg": "#ffffff", "primary": "#1d4ed8", "on-primary": "#ffffff"},
 "pairs": [["text", "bg", "normal"], ["on-primary", "primary", "normal"]],
 "tap-min": 44}
```
Colour values are `#rgb` or `#rrggbb` only. Each pair is `[text colour, background colour, kind]` with kind `normal` (4.5:1), `large` or `ui` (3:1). `tokens.css` must define `--color-<name>` for every color.

## Done when
`python scripts/design_lint.py workspace/` reports 0 errors for your files, and no review-id, task-budget or shared-id warning names them (directions stage: no lint needed, the sketches sit outside its reach). Run it yourself before replying, and quote the final line in CLAIMS (`lint_errors=0`). The self-check is logged for every screen and state you built or changed (the dev-spec stage changes none). In fix rounds, reply per finding as Fix rounds describes.
