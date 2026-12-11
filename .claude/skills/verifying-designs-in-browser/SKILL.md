---
name: verifying-designs-in-browser
description: Design-QA method for the hero flow, before client review, after every fix round, for the blind test and for the real-user test kit - a simulated first-time-user pass plus walking every flow of the HTML mockups full size in a real browser using only in-product clicks at mobile and desktop widths with timed task tests (mode A), re-walking touched screens after fixes (mode R), answering behaviour questions from the handoff documents alone (mode B), writing one flow-test file per flow for the lead's runner once flows and copy keys exist or change (mode T), or writing a test kit for about 5 real users (mode U).
---

# Verifying designs in the browser

Five modes. The mode is stated in your brief; do only that mode.

## Setup (modes A and R)
1. Do the browser checks in design-team-protocol (Browser checks): right project, over HTTP, styled. Any failure = `blocked`.
2. For every width, set the viewport with `resize_window` and confirm the screenshot is full size before judging (design-team-protocol, Browser checks, Full-size view). A view that is not full size is logged as such and judged no further. Judge from what you see; DOM values only back it up.
3. After each view, add a row to the viewed-states log (`URL | state | width | observation`). Log only states you opened; the log is your evidence.

## Fold test (mode A, and mode R on touched screens)
In mode A, run it after the first-time-user simulation, because it needs `04_screens.md`. For every screen you walk (mode R: every touched screen) whose `Fold test:` line in `04_screens.md` is not `none`, open it at 375 x 812 as it first opens, unscrolled, in its default state, in the client view (`#client` or `mockups/client.html`), and check exactly what that line names: each item is visible or it is not. Confirm the view is full size first (Setup step 2). Log it as one row with width `375 x 812` and, in the observation, each named item as `shown` or `not shown`. Each item not shown is a `W-` defect: MAJOR when the line cites the brief, a requirement or a task (`T1`), otherwise MINOR. A screen with no `Fold test:` line goes in OPEN for the ux-designer.

## Flow-test results (modes A and R)
The lead runs the flow-test runner after every build and fix round and names the latest `flow-tests/results-*.txt` in your brief. Each line reads `F-xx | size | step | action | PASS` or `FAIL: <what went wrong>`. A PASS line proves a route: the control was shown, the click or typing reached the expected screen, state or key, and a same-page action left the page where it was. Cite PASS lines instead of clicking that route again, for example `F-01 | completed by clicks (runner, results-screens.txt: 7 of 7 steps PASS at 360x800 and 1280x800)`. Walk by hand every flow or step that has a FAIL or is not in the file; mode R narrows this to the touched screens and the FAIL routes (Mode R). The runner checks routes, not the look or the experience, so you still view every state, judge at both widths, run the fold test and the task tests by eye, and look for what it cannot see: wording, overlap, covered fields, hesitation. In mode A, open the results file only after the first-time-user simulation, because it names the screens and keys a newcomer would not know.

## Mode A: walkthrough (`08_walkthrough.md`, or the `08_` file name your brief gives)
0. **First-time-user simulation (do this first).** Before you open `04_flows.md`, `04_screens.md` or `05_content.md`, take the user types (`U-x`) from `01_brief.md` and the core tasks from `00_strategy.md`, each phrased as the user's goal. Act as a newcomer of that user type who has read no spec: start on the product's first screen in the client view (`#client` or `mockups/client.html`) at 360, and attempt each task using only what the screens show. Note every place you hesitate (more than one plausible control, an unclear label, a control you had to hunt for) or misread (tapped the wrong thing, expected a different result), and how the attempt ended: `done | done with detours | gave up`. A give-up, or a wrong path a newcomer would likely take, is also a `W-` defect (MAJOR when it stops a core task). In a hero walk, simulate only the tasks the hero flow covers. This pass is simulated, not a user test, and is labelled so.
1. **Flow completeness by clicks.** For every flow in `04_flows.md`, go step by step using only controls a real user would see: links, buttons, form controls. The reviewer bar, URL editing and script clicks do not count. Write for each flow `completed by clicks | completed only via reviewer bar | not completable`. A step reachable only through the reviewer bar is a MAJOR defect ("prototype gap"). If the mockup has JavaScript, use it as a user would. A flow whose lines are all PASS in the latest results file may be rated from them (Flow-test results).
2. **Every state.** View each `#state-...` of each screen; for those you reached by the reviewer bar, mark them `bar` in the log.
3. **Two widths:** 360 and 1280 pixels (`resize_window`, full size confirmed as in Setup), plus the 375 x 812 fold test (Fold test section). Reset to desktop when done.
4. Check and record: broken links, console errors, horizontal scroll, overlapping or clipped text, covered fields (sticky bars), numbers split across lines, unreadable contrast you can see, copy that disagrees with `05_content.md`, a step count above the requirement, a dead end without a way back, state that does not match what the step should show.
5. **Task tests.** `00_strategy.md` lists tasks with a click or time budget. For each, count the clicks and screens from a fresh start to the goal, and write `task | budget | actual | pass|fail`. For a task with a 0-tap budget (for example "see what is overdue, due today and undated"), the fold test of its starting screen is the evidence: `T1 | 0 taps | fold test S-01 at 375 x 812: 3 of 3 shown | pass`, and `fail` when any item the task needs is not shown. Say it is simulated, not a user test.
6. Log defects as `W-01 | severity | screen/state | width | what you saw | how to see it again`.

File layout:
```
# Walkthrough
Flows: completed by clicks n of n; via bar only n; not completable n
States viewed: n
## First-time-user simulation (simulated, not a user test)
T1 | U-1 | path tried | hesitations and misreads (screen, what was unclear) | done | done with detours | gave up
## Flows
F-01 | completed by clicks | note
## Defects
W-01 | MAJOR | S-03 / error | 360 | what you saw | how to see it again
## Task tests (simulated, not a user test)
T1 | budget | actual | pass|fail
## Viewed-states log
URL | state | width | observation
## Verdict
pass | fail
```
Verdict `fail` while any BLOCKER or MAJOR is open.

## Mode R: re-walk after a fix round (`08_rewalk.md`, or the name your brief gives)
Input: the list `ID | file | exact change | check` from each owner, and the results file of the flow-test run after this fix round, which your brief names. Walk by hand only the screens and states the fixes touched, plus every route with a FAIL line in that file; for every other route, cite its PASS lines instead of clicking it again (Flow-test results). For every owner claim, open the screen in the browser, run the check, and write `ID | <verified, not fixed or cannot verify> | what you saw`. Mark verified only from what you saw yourself in the browser, never from the owner's claim alone; a PASS line backs up a route claim but does not replace opening it. Then walk each touched screen's neighbouring states for regressions and run the fold test (Fold test section) on each touched screen (new defects get new `W-` ids). End with: `owner claims: n, verified: n, not fixed: n, regressions: n, fold not shown: n`.

## Mode T: flow-test files (`flow-tests/F-xx.json`, `flow-tests/index.json`)
The lead runs these files with the flow-test runner after every build and fix round, so a broken route becomes a FAIL line before anyone walks it by hand. Write them once the flows and copy keys exist (before or with the hero flow); update them whenever your brief says flows or copy keys changed, or routes a FAIL to you because the test itself is wrong. You do not need the browser.
Inputs: `04_flows.md` (steps and failure branches), `04_screens.md` (screen ids, state names, `Fold test:` lines), `05_content.md` (copy keys), `mockups/` once built (read-only: confirm each key sits on its control, find each field's `id` or `name`), and the existing `flow-tests/*.json` when updating.
1. **Format.** The format spec is the header comment of `flow-tests/runner.html` (the lead copies it there before your first mode T brief); read it first. If it is missing, reply `blocked`. You cannot run a parser, so write strict JSON: double quotes, no comments (the header's `//` notes are not part of the format), no trailing commas. Paths in `start`, `url` and fold `url` are workspace-relative (`mockups/S-01.html`); the runner adds the rest.
2. **One file per flow:** `flow-tests/F-01.json` with `"flow": "F-01"`, the flow's title, and `start` at the flow's first screen.
3. **Steps.** Every user step in `04_flows.md` becomes a `click` or `type`, in order. Target controls by `copy` (the control's `data-copy` key). For a field you type into, use `sel` with the field's `id` or `name` from the mockup, because a label's key does not take typing; use `copy` only when the field itself carries the key. `go` is setup only (loading the screen a test starts from), never a way to skip a step the user clicks.
4. **Expect.** Every step that should change something gets an `expect`: `screen` when it moves to another screen, `state` when it shows a state, `visible` for the key that proves the result (a confirmation, the next heading), `hidden` for what must go away, `text` for typed text that should appear. When you expect a `state`, also list in `visible` a key only that state shows, so the step still proves the state if the state check cannot read it. Same-page actions (tick, Undo, expand, toggle) also get `"noScroll": true` inside their `expect`; the runner reads it nowhere else.
5. **Failure branches.** Each failure branch a user can reach by clicks gets its own file, `F-03-fail1.json` with `"flow": "F-03-fail1"`, numbered in the order `04_flows.md` lists them; it repeats the flow's steps up to the branch point, then clicks into the failure. A branch reachable only through the reviewer bar, or through a condition the prototype cannot produce (connection lost), gets no file: name it in OPEN as `not clickable: F-03 <branch>`.
6. **Fold.** Each screen whose `Fold test:` line is not `none` gets exactly one `fold` entry, `{"url": "mockups/S-01.html", "size": [375, 812], "visible": [<keys>]}`, in the first flow file that visits it, listing the copy key that marks each item the line names. Screens no flow visits go in `flow-tests/FOLD.json` with `"flow": "FOLD"`, `"widths": []` (no step run), `start` at the first of those screens and their fold entries. An item with no copy key to point at goes in OPEN for the content-designer.
7. **Index.** `flow-tests/index.json` is a JSON array of every test file's bare name in flow order, for example `["F-01.json", "F-01-fail1.json", "F-02.json", "FOLD.json"]`; the runner reads the files beside the index, so no folder goes in a name.
8. **Read back** every file: each key is in `05_content.md` (and, once mockups exist, on that control in the mockup), each screen id and state is in `04_screens.md`, and the JSON follows step 1.

The lead's linter checks these files once mockups exist: every `F-` in `04_flows.md` needs a file whose `flow` is that id, `index.json` must be a JSON list naming the files, and every key in `copy`, `visible`, `hidden` and fold `visible` must exist in `05_content.md`. A missing test is a warning while building and an error in the final check; a bad index or an unknown key is an error at once. The lead routes these lines to you.
Done when every flow in `04_flows.md` has a file, every clickable failure branch has a file, every screen whose `Fold test:` line is not `none` has exactly one fold entry, `index.json` lists every file, and the read-back holds. CLAIMS: `test_files=n flows=n/n failure_branches=n not_clickable=n fold_entries=n`.

## Mode B: blind comprehension test (`10_blind_test.md`)
You are a fresh instance. Read **only** the files named in your brief (the handoff documents). You have not seen the interview, research, reports or earlier drafts. You do not need the browser.
1. The brief gives 10 behaviour questions.
2. Answer each using only those files, citing file and ID (`S-03, 04_screens.md`). Some questions are an engineer's (what a component does in its error state): answer them as the developer building the product would, usually from `12_dev_spec.md`.
3. If the package does not answer it, write `NOT ANSWERABLE` and what is missing. Never guess.
4. Report `answered=n not_answerable=n` and which files you opened. The lead scores the answers.
Note for the lead: this tests the handoff text, not the mockups.

Format: one line per question, `Q1 | answer | cite`.

## Mode U: real-user test kit (`08_user_test_kit.md`)
A kit the client runs with about 5 real people after handoff. The department has not run it, so the file opens with "To be run with real users; not yet run." You do not need the browser.
Inputs: `01_brief.md` (user types `U-x`, outcomes `O-xx` with their measures), `00_strategy.md` (tasks and budgets), `04_flows.md`, and your latest walkthrough (its first-time-user simulation shows where to watch closely).
Write, in this order:
1. **Who:** about 5 people spread across the brief's user types, with 2 or 3 screening questions that find them.
2. **Script:** welcome; consent and recording; "we are testing the design, not you"; think aloud; no help during tasks; wrap-up.
3. **Task cards,** one per core task: the goal in the user's words (never a button or screen name), the starting screen, what counts as success, the tap budget from `00_strategy.md`, what to watch for, and the `O-xx` it serves.
4. **Questions:** after each task, ease on a 1-to-7 scale and "what did you expect to happen?"; at the end, 3 to 5 questions tied to the outcomes.
5. **Results sheet:** `participant | task | success yes/no | taps | time | hesitations | ease 1-7 | quote`, and per outcome which result feeds its HEART signal.
Done when every core task has a task card, every outcome is served by at least one task or question, and the script runs from welcome to wrap-up.

## Done when
Mode A: the first-time-user simulation has a line per core task, all flows rated, all states viewed and logged, every walked screen whose `Fold test:` line is not `none` has a 375 x 812 log row marking each named item `shown` or `not shown`, tasks measured. Mode R: every owner claim has a verdict, and every touched screen whose `Fold test:` line is not `none` has that 375 x 812 log row. Mode T: its done line above. Mode B: all 10 questions answered or `NOT ANSWERABLE`. Mode U: the kit meets its done line above.
