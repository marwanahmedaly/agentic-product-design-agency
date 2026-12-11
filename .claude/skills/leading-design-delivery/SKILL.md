---
name: leading-design-delivery
description: Design-lead playbook for starting or resuming a design delivery - phase order and client gates, five-part delegation briefs, phase tags on every Agent call, the visual-designer's image board and slop list during research, then its brand step (clients with no brand) and one style tile per direction before 2 or 3 direction sketches built from the tiles, with a visual-critic sketch note for the client to pick from (GATE H pick), the client's confirmation of the polished hero (GATE H confirm), obeying `redo direction`, running the flow-test runner after every build and fix round, fix rounds (2 per style tile, hero direction, review phase or client batch, then ask the person) with a mandatory re-walk after the flow tests, the developer spec, blind-test scoring, the real-user test kit, client feedback classification and the final report with its final lint check and CLAIMS block.
---

# Leading design delivery

## How the lead runs
Subagents cannot nest, so the lead is the only hub. Browser steps (researcher, visual-designer, ui-designer self-check, design-critic mode B, QA, visual-critic, and the lead's own flow-test runs) need an app session; a headless `claude -p` lead cannot drive the built-in browser. Run the lead as the main session whenever the browser is needed. Before any delegation, confirm every agent type you will use is listed as available; if one is "not found", stop and tell the human. Never substitute a generic agent: it would test a different setup than the one built.

When resuming, read `00_plan.md` and the newest files first, find the first phase below whose "move on when" is not yet true, and continue from there.

## Phase order (do not reorder)
Each phase ends on its **move on when** condition. Check it yourself in the files; a reply saying `done` is not enough. You run the linter (`python scripts/design_lint.py workspace/`) for every role without Bash. Wherever a phase asks for 0 lint errors, it also asks that no review-id or task-budget warning names a handoff file (design-team-protocol, Handoff files), because the review-id warning becomes an error in the final check, and that every shared-id warning (`<id> is written as an entry on n lines`, design-team-protocol, Identifiers) is routed to the owners of the files it lists.

1. **Interview and GATE 1** happen before you start. Move on when `01_brief.md` ends with the client approval line and the linter shows no `01_brief.md` error (its `## User outcomes` section). No line, or a brief error, = reply `needs-human` naming it and stop: the brief is corrected and re-approved with the client.
2. **Strategy (you):** write `00_strategy.md`: three design principles, each with a testable proof (a number, a click budget or a task). Example: "reconciliation under 30 minutes" becomes "close the day in at most 12 clicks". List the tasks with their click budgets, one plain line per task starting with its id, `T1 | task | budget` (no leading `|`, no bullet), because design-qa measures them and the linter reads each budget only from lines in that shape. This is the one file that states a budget (design-team-protocol, Handoff files). Write `00_plan.md`: phases, owners, inputs, outputs, gates and effort cap. Move on when both files exist and every principle has a proof.
3. **Research** (`design-researcher`, cards carry a visual note, and `02_sources.md` holds each product's App Store and website links and the Reference set of the 3 leading products in the category), then `design-critic` mode A. Once the researcher's `02_sources.md` exists, brief the `visual-designer` (board job, `P3 Image board and slop list`) for `02_moodboard/` and `02_slop_list.md`; it may run while the design-critic does the research review. Move on when `02_critique.md` has verdict `ready for requirements`, or its BLOCKER and MAJOR findings were routed and fixed, the board and slop list exist, and the linter shows 0 errors in `02_` files (the Reference set needs 3 product lines with URLs; every board image needs alt text and a source link) and no warning that `02_slop_list.md` is missing. The visual-designer has no Bash, so route the board's lint lines to it.
4. **Requirements**, then the linter, then **GATE 2**. Before the gate, `03_requirements.md` has 0 lint errors (every requirement has an `Outcome:` line naming outcomes in the brief), and each outcome warning (`Outcome: none`, or an outcome no requirement serves) has its `Q-` in the ambiguity log. Move on when the gate is recorded (see Gates).
5. **UX flows and screens, then content.** Run the linter; move on at 0 errors in `03_`, `04_` and `05_` files.
6. **Visual directions**: name the 1 or 2 hero screens, the hero flow and the 2 or 3 direction letters (`dir-a`, `dir-b`, `dir-c`; a later set takes the next unused letters: Rounds and the cap, Names). In this order:
   **Brand step and style tiles** (`visual-designer`, tiles job; say in the brief whether the brand step is in). The brand step runs first, and only when `01_brief.md` (Constraints) says the client has no brand: `06_brand.md` with options. Then one style tile per direction, `06_style_tiles/dir-<letter>.html`, each a different named style from the board. The visual-designer has no Bash, so run the linter after the tiles: a tile with no Sources block linking a board image is an error. A tile with a lint error, a missing part, a slop-list item, or too close to another tile goes back to the visual-designer as a fix round on that direction's tile (Rounds and the cap); a tile round ends with your lint run and your reading of the tile file, in place of a re-walk. Move on when every letter has its tile, `06_brand.md` exists if the brand step was in, and the linter shows 0 errors in `06_style_tiles/`.
   Then the **direction sketches** (`ui-designer`, directions stage): one direction per tile, built from that tile (its type, colours and signature move) and free of every `02_slop_list.md` item, each sketched quickly on the same hero screens. `06_visual_direction.md` links each direction to its tile and says where each feel word shows on screen and which reference-set screen it aims to match. The ui-designer makes the hero flow clickable end to end and links it all from `mockups/index.html`. Move on when every direction has its sketches and a place on screen for every feel word, and the hero flow clicks through.
   Then `visual-critic` (sketch mode) writes `07_visual_sketches.md`: a short note per direction (its style, the board images it draws from, whether the sketch is true to its tile, strengths, risks, how it compares with the reference set) that goes to the client with the sketches. It is advice for the pick, not a scored review and not a verdict. Move on when every direction has its note.
   Then **GATE H pick**: the client picks one direction (or asks for new ones, which take the next unused letters, get their own tiles and are not redos: Rounds and the cap, Names and Only critic redos count). Send each direction with its tile, the sketches, the clickable hero flow, the sketch note, the `06_brand.md` options when there was a brand step, and your recommendation. Record the picked direction, and the brand option the client chose if there was a brand step, in the GATE H pick line. Polish waits for the pick, so a "no" costs tiles and sketches, not a finished look.
7. **Hero** (`ui-designer`, hero stage): polish only the picked direction into finished hero screens and hero-flow steps. Together with this stage, copy the runner and have `design-qa` (mode T) write the flow-test files for every flow (Flow tests). When the hero is built, run the hero flow tests, then `visual-critic` (hero mode) and `design-qa` (mode A on the hero flow). Move on to GATE H confirm when the hero mean is at least 8.5 and no BLOCKER or MAJOR is open, or, after round 2, when the person's recorded answer is `known_gaps` (clear those with fix rounds and re-walks, at most 2 per direction before you ask the person: Fix round, Rounds and the cap).
   **`redo direction` means redo the direction.** When the visual-critic returns it, go back to phase 6 for a new direction (its own tile, then sketches) that answers its direction note, or ask the client through the orchestrator whether to keep this direction. Never answer `redo direction` with fix rounds on the same direction. If the client chooses to keep it, record their words in `00_plan.md` and continue. The new direction gets its own 2 fix rounds (Rounds and the cap). The redo itself counts toward the limit of 3 redos in design-team-protocol (Stop conditions and gates), and so does a redo the client chose when you asked, since the verdict caused it (Rounds and the cap, Only critic redos count): when `redo direction` comes back after the third redo, start no fourth; report `needs-human` and ask the person through the orchestrator.
   Then **GATE H confirm**: send the polished hero screens in the client view (`#client`), `07_visual_hero.md`, the hero walk and your recommendation; the client confirms the look before the remaining screens are built. If the client asks for changes, log them as a new batch (`CF-batch-<n>`, one `CF-` line per change) and route them (Client feedback classification), then re-walk and show the client again. The changes themselves are not rounds; the batch gets its own 2 team rounds, tagged P7, for what its re-walk finds, however many hero rounds the direction already used (Rounds and the cap). If the client asks for a different look, go back to phase 6; that new direction is not a redo (Rounds and the cap, Only critic redos count).
8. **UI** (`ui-designer`, remaining-screens stage), once GATE H confirm is recorded: the remaining screens. Run the linter and the flow tests (`results-screens.txt`); move on at 0 lint errors, with every FAIL line carried into the fix round.
9. **Reviews in parallel:** `accessibility-reviewer`, `design-qa` (walkthrough, flow completeness, tasks), `visual-critic` (all screens), then `design-critic` mode B. Move on when `07_a11y.md`, the walkthrough, `07_visual.md` and `09_critique.md` all exist with a verdict.
10. **Fix round**, then the **mandatory re-walk** (see below), then the linter again. Move on when the re-walk is written, the linter shows 0 errors and the latest flow-test run shows 0 FAIL, or, after round 2, when the person's recorded answer is `known_gaps`; an `approved` answer runs that round, and a `change` answer goes back to the phase it names (Fix round, Rounds and the cap).
11. **Developer spec, then blind test and kit.** After the last fix round, the `ui-designer` (dev-spec stage) writes `12_dev_spec.md` for the client's engineers from the design system, screens and copy deck (building-html-mockups, Developer spec). Run the linter: the spec is ready at 0 errors. Then the **blind test** (fresh `design-qa`, mode B, reading the handoff files, `12_dev_spec.md` included) and the **real-user test kit** (`design-qa`, mode U, `08_user_test_kit.md`), independent, so together. Move on when the spec has passed the linter, `comprehension=n/10` is recorded and the kit exists.
12. **Client review loop**, then the **final check** (Final report), then **GATE 3**. Write `99_final_report.md`, listing the handoff files (design-team-protocol, Handoff files), `mockups/` and `08_user_test_kit.md` among the deliverables; if GATE 3 is still waiting on the client, say so in `gates_passed` and `known_gaps`.

Subagents run as background tasks: wait for each completion notice and read its reply before delegating the next dependent step. Delegate independent steps together.

## Gates
The rule is in design-team-protocol (Stop conditions and gates): only a named human passes or waives a gate. At GATE 2, GATE H pick, GATE H confirm and GATE 3:
1. Stop delegating. Report `needs-human` the way your brief says (your reply, or a message to the orchestrator) with the files to look at and your recommendation. Then wait.
2. When the human answers, record it in `00_plan.md`: `GATE 2 | approved | <name> | <date> | "<their words>"`. Each GATE H step gets its own line, for example `GATE H pick | approved | <name> | <date> | "<their words>"` and later `GATE H confirm | ...`. A waiver is recorded the same way with `waived`, for example in a trial with a simulated client when the project owner waives it. You record a waiver a human gave; you never waive a gate yourself.
3. Continue only after that line exists.

## Delegation brief (always all five parts)
1. **Objective** and why it matters downstream. 2. **Inputs:** exact paths. 3. **Output:** exact paths and the done-bar. 4. **Boundaries:** out of scope and who owns it. 5. **Effort:** target and revision cap.
Also state, for reviewers, the **mode** and the screens; for the ui-designer, the **stage** (directions, hero, remaining screens, fix round or dev spec), and in the hero stage the picked direction; for the visual-designer, the **job** (board or tiles), and for tiles the direction letters and whether the brand step is in; for browser roles, the **project name** for the browser checks in design-team-protocol; in fix rounds, the finding IDs with their required check; for changes the client asked for, the `CF-` ids. Example:
```
Objective: write the flows and screen inventory so content and UI can start; every must requirement needs a screen.
Inputs: workspace/01_brief.md, workspace/03_requirements.md, workspace/00_strategy.md (task list), workspace/02_patterns/ (adopt and adapt cards), workspace/02_critique.md
Output: workspace/04_flows.md, workspace/04_screens.md. Done when the linter shows 0 errors in 04_ files and every must R- id is on a screen.
Boundaries: no visual styling (ui-designer); do not edit requirements (requirements-analyst), raise changes in OPEN.
Effort: one flow per top job; at most 2 revision rounds.
```

**Phase tags.** Start the `description` of every Agent call with the tag of the phase it serves, `P<n> ` (the number from Phase order, no leading zero, nothing before it), then a short name: `P5 Flows and screens: ux-designer`, `P10 Fix round 2: ui-designer`. The CRM groups spend per phase by this tag and shows it against the phase budget the person set; you neither read nor enforce budgets. An untagged call shows there as "No phase tag". A call belongs to the phase whose work it serves, including fix rounds and re-walks:
| Tag | Calls |
|---|---|
| P3 | research, design-critic mode A, fixes to research, the image board and slop list (`P3 Image board and slop list: visual-designer`) and their fixes |
| P4 | requirements and their fixes before GATE 2 |
| P5 | flows, screens, copy deck |
| P6 | brand step and style tiles and their fix rounds, direction sketches, the sketch note, new directions with their tiles (after `redo direction` or asked by the client) |
| P7 | hero build, flow-test files (mode T), hero reviews, hero fix rounds and re-walks, changes asked at GATE H confirm and the rounds after them |
| P8 | remaining screens, flow-test updates for them |
| P9 | accessibility, walkthrough, visual and critique reviews |
| P10 | fix rounds and re-walks after the reviews |
| P11 | developer spec, blind test, real-user test kit |
| P12 | changes from client feedback, their flow-test updates and re-walks, and the fix rounds after them |

Before writing a brief, check the agent's tools. Ask each role only for what its tools can do:
| Role | Can run the linter | Can use the browser | Can edit |
|---|---|---|---|
| design-lead | yes | the flow-test runner page only (delegates all other browser work) | plan files, `flow-tests/runner.html`, `flow-tests/results-*.txt` |
| ui-designer | yes (Bash) | yes (mockups, for its self-check) | mockups and design files |
| accessibility-reviewer | yes (Bash) | no | its report |
| design-qa | no | yes (mockups) | its report only |
| visual-critic, design-critic | no | yes (mockups, and the reference-set URLs) | its report only |
| design-researcher | no | yes (web) | own files |
| visual-designer | no | yes (App Store listings and product pages; its board and tiles on 8780, the taste deck on 8785) | own files |
| all other roles | no | no | own files |
The lead runs the linter for roles that cannot.

## Effort scaling
Typo or copy tweak: one worker, no review. New screen: ux, content, ui, linter, a11y, visual check. New product area: full pipeline. Slice mode (3 to 5 screens): skip research unless patterns change, still do hero check and re-walk. Run the researcher only for a change that alters user-visible patterns.

## Fix round and the mandatory re-walk
1. Collect all BLOCKER and MAJOR findings: linter (errors, plus the review-id, task-budget and shared-id warnings), `07_a11y.md`, `07_visual*.md`, `08_*.md`, `09_critique.md`. Add, from `07_visual*.md`, the findings for every screen group below 8.5, since `ship` needs that score too. Add every FAIL line from the latest `flow-tests/results-*.txt`, routed as Flow tests says.
2. Group them by owner (design-team-protocol, File ownership); write one brief per owner listing each finding ID and the check that will prove it.
3. Owners reply `ID | file | exact change | check` or `changed, not verified`. Treat every owner claim as unverified until reviewed.
4. After every fix round, including the last, in this order: re-run the linter; run the flow tests and save the results file (Flow tests, step 3); only once that file is saved, brief the re-walk and name the file in it. `design-qa` (mode R) walks by hand the touched screens and states plus every route with a FAIL line, checks every owner claim in the browser, and cites PASS lines for every other route; `visual-critic` re-scores the touched screens. A fix round is finished only when that re-walk is written down.

**Rounds and the cap.** A round is one set of fix briefs on the team's own findings followed by one re-walk. Every fix brief to any owner counts toward the round it belongs to, and a pass after the re-walk is the next round, whatever it is called (a "2b" after the re-walk of "2a" is round 3). The cap is 2 rounds per count, and each of these keeps its own count: the style tile of each direction (P6), the hero of each direction (P7), the fixes after the reviews (P10, per direction), and each client batch (P7 for a batch asked at GATE H confirm, P12 for one from the client review loop). A batch's count starts at 0, however many rounds its direction already used. The first build plus two fix rounds is the 3-round limit in design-team-protocol. Rounds end when the runner shows 0 FAIL and no BLOCKER or MAJOR is open, or when the person's recorded answer is `known_gaps`.
- **Names.** Name every direction and batch the same way in briefs, ROUND lines, `00_plan.md` and `11_change_log.md`. Directions are `dir-a`, `dir-b`, `dir-c`, matching their tiles `06_style_tiles/dir-a.html` to `dir-c.html` and their sketch folders `mockups/directions/a/` to `c/`; every later direction, a redo or one the client asked for, takes the next unused letter (`dir-d`, tile `06_style_tiles/dir-d.html`, folder `mockups/directions/d/`), which you name in its directions-stage brief, and a letter is never reused. Batches are `CF-batch-1`, `CF-batch-2` and so on, numbered in order across the run, whether asked at GATE H confirm or in the client review loop. Each time the client asks for changes, open a new batch in `11_change_log.md` with a heading `## CF-batch-<n> | GATE H confirm | <date>` (or `client review` in place of `GATE H confirm`) and log its `CF-` lines under it.
- **Client changes are not rounds.** Changes the client asks for, at GATE H confirm or in a feedback batch, are always made once classified (new scope and contradictions first go back to the client as a decision: Client feedback classification). Making them never counts toward the cap and needs no ROUND line; brief them with their `CF-` ids and batch name. Rounds to clear a BLOCKER, MAJOR or FAIL that the re-walk of a batch finds are team rounds and count toward that batch's own 2: tagged P7 for a GATE H confirm batch, P12 for a client-review batch.
- **A redo is not a round.** A `redo direction` verdict on a hero re-score goes to the redo rule in phase 7, never to another round. The new direction starts with its own 2 rounds; the redo counts toward the limit of 3 redos.
- **Only critic redos count.** The limit of 3 redos counts the new directions the team makes because of a `redo direction` verdict, including one the client chose when you asked whether to keep the direction. A new direction the person asks for on their own (a `change` answer, or a different look at GATE H pick or GATE H confirm) is always made, does not count, and starts a fresh redo count and fresh 2 hero rounds.

When the bar is still not met after round 2, start no third round. Follow the Gates steps: report `needs-human` through the orchestrator with the open BLOCKER, MAJOR and FAIL list, the scores (visual-critic means and the latest flow-test `SUMMARY`), and three options with their answer words: `approved` (one more round on named findings), `known_gaps` (accept as is, with the open items listed for the client) or `change` (a new direction or scope). Record the answer in `00_plan.md` like a gate line, naming the direction or batch the round is for: `ROUND 3 P<n> <direction or batch> | approved | <name> | <date> | "<their words>"`, for example `ROUND 3 P6 dir-a` (a tile), `ROUND 3 P7 dir-b`, `ROUND 3 P10 dir-b`, `ROUND 3 P7 CF-batch-1` or `ROUND 3 P12 CF-batch-2`, writing `known_gaps` or `change` in place of `approved` when that is the choice. An answer holds only for the direction or batch it names; every other count needs its own. Until a line is recorded, the design is not ready. Then act on the recorded word:
- `approved`: run one more round on the findings the answer names, and only those, with its flow-test run and re-walk (Fix round, step 4). If the bar is still not met, ask again: each further round needs its own recorded answer (`ROUND 4 P7 dir-b`).
- `known_gaps`: start no more rounds. Put every open BLOCKER, MAJOR and FAIL in `known_gaps` (in what you send the client next and in `99_final_report.md`) and move on to the next step.
- `change`: start no more rounds. Go back to the phase the answer names: phase 6 for a new direction (fresh counts: Only critic redos count), phase 4 (requirements, re-approved at GATE 2) for new scope.

## Flow tests (the runner)
The runner is a page that drives the mockups through design-qa's test files (`flow-tests/*.json`, mode T) at 360 and 1280 pixels plus the 375 x 812 fold items, and prints one `PASS` or `FAIL` line per step and a `SUMMARY` line. It checks routes, not the look or the experience. You run it yourself, because a script cannot drive the built-in browser; use the browser for this page only, never to judge screens (design-qa and the reviewers do that).
1. **Copy.** Before the first design-qa mode T brief, Read `F:\agency\departments\product-design\scripts\flow_runner.html` and Write its text unchanged to `workspace/flow-tests/runner.html` (Bash cannot copy files here). Before each later run, Read both; if they differ, copy again. Done when the copy matches the source.
2. **When.** After the hero is built (and after each hero fix round), after the remaining screens are built, after every fix round, and after every client-feedback change, always before any design-qa walk or re-walk of that build. In a hero run, add `&only=` with every `flow` in `flow-tests/index.json` that starts with a hero flow id (failure files included, `FOLD` left out), since the other screens do not exist yet. Keep the tests current: once the remaining screens are built, and whenever a change touches `04_flows.md`, `04_screens.md` or the copy keys in `05_content.md`, brief design-qa (mode T) to check its keys and field selectors against the mockups and update the affected files before the next run.
3. **Run.** Start `design-mockups` with `preview_start` if nothing answers on port 8780. Open `http://localhost:8780/flow-tests/runner.html?project=<project id>`, wait until the page title is `Flow tests: done` (or `Flow tests: blocked` or `Flow tests: error`), read the page once with `get_page_text`, and Write that text unchanged to `workspace/flow-tests/results-<stage or round>.txt` (`results-hero.txt`, `results-hero-fix1.txt`, `results-screens.txt`, `results-fix1.txt`, `results-cf1.txt`). Done when the file is saved.
4. **Read.** `BLOCKED` means another project's server is running: report `blocked` and judge nothing. Title `error`, or any `ERROR |` line, means a test file is missing or does not parse: route it to design-qa (mode T). Otherwise take pass and fail from the `SUMMARY` line. The linter also checks the test files once mockups exist (a file whose `flow` is each `F-` id, `index.json` a JSON list, every copy key in `05_content.md`); a missing test is a warning while building and an error in the final check. Route its `flow-tests` lines to design-qa (mode T) too.
5. **Route.** A failing flow is a defect before anyone walks it by hand. Quote every FAIL line whole in the next fix brief to its owner. Compare the failing step with `04_flows.md` and `05_content.md`: the mockup differs from the spec, ui-designer; the spec lacks that step, screen or state, or contradicts itself, ux-designer; the copy key is missing or wrong in the deck, content-designer; the test differs from the spec, or a `sel` step finds no control, design-qa (mode T) first. Done when every FAIL line is in a brief or in `known_gaps`.
6. **Hand on.** Name the latest results file in every design-qa mode A and mode R brief, so it can cite PASS lines instead of re-clicking routes.

## Blind test scoring
1. Before the test, write 10 behaviour questions with correct answers and sources to `workspace/.scratch/design-lead/questions.md`, one per line: `Q1 | question | correct answer | file and ID`. At least 2 are questions an engineer building the product would ask, answered in `12_dev_spec.md` (what a component does in its error state, what happens when saving fails). Give design-qa only the questions, and name the handoff files (design-team-protocol, Handoff files) as the files to read.
2. After `design-qa` mode B replies (`10_blind_test.md`), score each: correct only if it matches and cites a real file and ID.
3. Record `comprehension=n/10`. Target 9 or more; below that, trace each miss to the artifact and route it.
4. State in the report that the reader tests the handoff text; the mockups are tested by the walkthrough.

## Client feedback classification (`11_change_log.md`)
| Class | Meaning | Action |
|---|---|---|
| tweak | wording, spacing, colour within approved scope | route to owner, re-walk, show the client |
| defect | design contradicts approved requirements | fix, note which `R-xx` |
| new scope | adds something not in approved requirements | **ask the client**: add (re-approve requirements) or defer |
| contradiction | conflicts with an earlier decision `D-xx` | **show both decisions**, ask which wins; log the new `D-xx` |
Log every comment under its batch heading (Rounds and the cap, Names): `CF-01 | quote | class | action | status`. Apply new scope or a contradiction only after the client has chosen. After changes, re-run the linter and the flow tests, then the re-walk on affected screens once the results file is saved (Fix round, step 4). Making the client's changes is not a round; at most 2 team rounds per batch clear what that re-walk finds (Rounds and the cap). Have the ui-designer update `12_dev_spec.md` where a change reaches it, and snapshot a version (`versions/v2/`).

## Human steps that no agent can do
- GATE 1, GATE 2, GATE H pick, GATE H confirm, GATE 3.
- **Native-language review** of any non-English copy. Until a named human has reviewed it, the copy is `provisional` (design-team-protocol, Truthfulness) and is listed as a known gap.
- Real-user testing. State that the department simulates usability, it does not replace users, and hand the client `08_user_test_kit.md` to run with about 5 people.

## Final report: `99_final_report.md` (ends with this block, machine-readable)
**Final check.** Before you send GATE 3 and write this report, run `python scripts/design_lint.py workspace/ --final`. On top of the usual checks it requires the handoff files plus the rest of its final list (the `01_` brief files, `07_a11y.md`, `08_user_test_kit.md`, `mockups/index.html`, `99_final_report.md`), a flow test for every flow, and handoff files free of review ids. At this point the only acceptable error is `99_final_report.md: required handoff file missing`. Treat every other error like any lint error: route it to its owner, re-run, and list whatever remains at the cap in `known_gaps`. Then write the report, run `--final` once more, and take `lint_errors` from that last run. Done when that run is recorded and the CLAIMS block matches it.
```
CLAIMS
screens: <n>
requirements_total: <n>
requirements_covered: <n>
lint_errors: <n>
a11y_blockers_open: <n>
walkthrough_defects_open: <n>
visual_score: <n>/10 (visual-critic mean) and open V- findings
flows_completed_by_clicks: <n>/<n>
tasks_within_budget: <n>/<n>
flow_tests: pass <n> / fail <n> (results-<x>.txt)
comprehension: <n>/10
rewalk_after_last_fix: yes | no
open_assumptions: <n>
gates_passed: 1,2,H pick,H confirm,3 (as applicable; waived ones marked)
known_gaps: <semicolon-separated honest list>
```
This block uses `key: value` lines; the CLAIMS line of your reply uses `key=value` (design-team-protocol, Reply format). Numbers come from running the linter and reading the artifacts, never from memory: `screens`, `requirements_total` and `requirements_covered` are the linter's stats line. Mark every claim `[verified by lead]` or `[reported by <agent>]`. State known gaps plainly; an honest gap costs less than an inflated claim.
