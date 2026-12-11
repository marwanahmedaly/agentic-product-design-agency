> Internal working manual, kept as written. Paths such as `projects/`, `departments/` and the CRM belong to the private workspace this department was built in and are not part of this repository.

# Product Design Department

Twelve agents that turn a client's vague idea into a signed-off, buildable design package of HTML/SVG mockups. They follow the rules in [`docs/agent-authoring-standard.md`](agent-authoring-standard.md).

## Goal (adopted 2026-12-07)

**Mission:** help the client build the right product, designed so well that its users complete their key tasks quickly and enjoy doing it, at the standard of the best products in its category, and hand it over so engineering builds exactly what was designed.

Built from what large companies expect of their design departments (McKinsey *The Business Value of Design*, NN/g UX maturity, InVision *The New Design Frontier*, Google HEART, IBM Enterprise Design Thinking, O'Reilly *12 qualities of effective design organizations*).

| # | Commitment | How a run proves it |
|---|---|---|
| 1 | Outcomes, not features | every screen traces to a user outcome in the brief; success measures agreed at GATE 1 for the client to track after launch |
| 2 | Best-in-class craft | visual score of at least 8.5 out of 10, judged side by side against the leading products found in research |
| 3 | Proven by trying it | every flow clicked end to end in its final state; every task within its tap budget; real-user tests when the client can provide users, otherwise labelled simulated |
| 4 | Find problems early | hero screens and key flows tried before everything is built; every fix re-checked and must not create new defects |
| 5 | Handoff nobody can misread | blind test at least 9 out of 10; no contradictions between handoff files; design system ready for engineers |
| 6 | The client stays in control | clear gate questions, each with a recommendation; the final report says "not ready" whenever the bar is not met |
| 7 | No waste | time and tokens tracked per role; rework rounds kept to a minimum |

**When they conflict:** user outcomes and quality first, then a clear handoff, then speed and cost.

**Ready means**, at GATE 3: no open BLOCKER or MAJOR defect of any kind; visual score at least 8.5; every flow clicked through in its final state; blind test at least 9 out of 10.

Status (2026-12-07): the agents and skills now carry commitments 1, 2, 4, 6 and part of 3 (fixes 1, 2, 4, 6, 7, 8 of `projects/design-todo-app-for-mobile/analysis/agency_weaknesses.md`). Fix 3 is in place too: ui-designer, visual-critic, ux-designer and design-critic run on Sonnet at medium effort (the lead stays Sonnet medium; the other six stay Haiku xhigh). Fix 5 is in place too: scripted flow tests (`scripts/flow_runner.html`, see "How we know it's good"). Fix 9 is in place too: the linter checks outcomes, the reference set, flow tests, review IDs in handoff files and tap budgets, and the ui-designer writes a developer spec (`12_dev_spec.md`). Fix 10 is in place too: the CRM shows each phase's estimated cost and tokens against `budgets.json` (a warning only, nothing stops), the lead tags every task with its phase, fix rounds stop at 2 (per hero direction, per direction after the reviews, and per batch of client changes) and then ask the person, client-asked changes are never capped, only critic-caused redos count toward the limit of 3, re-walks follow the flow-test run, and reserved ID ranges are gone. None of this has been tried in a real run. A real-agency visual workflow was added after that (2026-12-07, agent 12 `visual-designer`: taste deck, image board, slop list, brand step, style tiles; see the pipeline below), also untried. The earlier mission ("convert human intent into decisions an engineering team cannot misread, backed by evidence, checked mechanically where possible, and approved by a human at each gate") is now commitments 5 and 6.

## The team

| # | Agent | Job | Owns (writes) |
|---|---|---|---|
| 1 | `design-lead` | hub: strategy, plans, delegates, routes feedback, enforces the re-walk, writes the final report | `00_plan.md`, `00_strategy.md`, `11_change_log.md`, `99_final_report.md` |
| 2 | `discovery-interviewer` | interviews the client, grill-me style; writes user outcomes (`O-01`...) with HEART-style measures | `01_brief.md`, `01_decision_log.md`, `01_assumptions.md` |
| 3 | `design-researcher` | browses similar products, extracts patterns, names the best-in-category reference set (3 leading products) and lists product links for the board | `02_patterns/`, `02_sources.md` |
| 4 | `design-critic` | independent critique of research and of the design; judges the rendered mockups in the browser and checks each core task against the reference products | `02_critique.md`, `09_critique.md` |
| 5 | `requirements-analyst` | numbered testable requirements, each naming the outcome it serves; scope, ambiguity log | `03_requirements.md` |
| 6 | `ux-designer` | flows, information architecture, screen inventory, states | `04_flows.md`, `04_screens.md` |
| 7 | `content-designer` | copy deck and tone of voice | `05_content.md` |
| 8 | `ui-designer` | 2 or 3 direction sketches built from the style tiles, then the picked direction's hero screens, design system and clickable HTML/SVG mockups; has the browser and self-checks every screen it builds or changes at 360 and 1280 | `06_visual_direction.md` (points to the picked tile), `design-system/`, `mockups/`, `12_dev_spec.md` |
| 9 | `accessibility-reviewer` | independent accessibility audit | `07_a11y*.md` |
| 10 | `design-qa` | simulated first-time-user pass, browser walkthrough by clicks only, task tests, re-walk after fixes, blind comprehension test, real-user test kit | `08_*.md` (incl. `08_user_test_kit.md`), `10_blind_test.md` |
| 11 | `visual-critic` | art director: notes on the direction sketches, then scores visual quality full size at 3 widths against the reference set (bar 8.5), and checks the look is distinctive, not an AI default (slop list) | `07_visual*.md` |
| 12 | `visual-designer` | art director for the look before any screen: department taste deck, image board of real linked screens, slop list (P3); brand step for clients with no brand and one style tile per direction (P6) | `02_moodboard/`, `02_slop_list.md`, `06_brand.md`, `06_style_tiles/`, `taste-deck/` |

Claude Code subagents cannot nest, so `design-lead` is the only hub and everyone else is one level below it.

## Pipeline and gates

```
 [interactive session]            [headless run led by design-lead]                          [client loop]
 1 INTERVIEW ─GATE 1─► STRATEGY ► 2 RESEARCH + BOARD ► 3 REQUIREMENTS ─GATE 2─► 4 UX ► 5 CONTENT ► BRAND? + STYLE TILES ► 2-3 DIRECTION SKETCHES ─GATE H pick─► HERO SCREENS ─GATE H confirm─► 6 UI (rest)
  interviewer           lead         researcher+critic+visual-designer   analyst   ux   content   visual-designer, then ui + visual-critic notes              ui + visual-critic + qa

 ► 7 A11Y + 8 QA + VISUAL REVIEW (parallel) ► 9 CRITIQUE ► fix round ► RE-WALK (mandatory) ► 10 BLIND TEST ─► 11 CLIENT REVIEW ─GATE 3─► HANDOFF
```

| Gate | Who decides | Passes when |
|---|---|---|
| **GATE 1** brief sign-off | client (human) | client has read the brief, decision log and assumptions list back and approved |
| **GATE 2** scope sign-off | client (human) | client approves the requirements and the out-of-scope list |
| **Machine gate** | `scripts/design_lint.py` | exit code 0: IDs trace, states covered, contrast, a11y basics, self-contained HTML |
| **GATE H, pick** | client (human) | client picks one of the 2 or 3 direction sketches (with the visual-critic's note on each, and a clickable hero flow) |
| **GATE H, confirm** | client (human) | client confirms the polished hero screens of the picked direction (after visual-critic hero mode at 8.5 and the design-qa hero flow) before the remaining screens are built |
| **GATE 3** final approval | client (human) | client approves after seeing the walkthrough report and the visual review; the final report says "ready" only if the "Ready means" bar above is met |
| **Re-walk** | design-qa | every owner fix claim is checked in the browser after the last fix round; no "done" without it |

Visual workflow (2026-12-07, untried): in discovery the client picks A/B pairs on the department taste deck (`taste-deck/index.html`, `taste-deck` launch config, port 8785); the picks go into the brief and decision log. In P3 the researcher keeps the pattern cards and reference set and lists product links; the visual-designer then builds the image board (`02_moodboard/index.html`, real images linked full size, never downloaded) and `02_slop_list.md`. In P6 the visual-designer runs the brand step (`06_brand.md`, only when the client has no brand), then one style tile per direction (`06_style_tiles/dir-a.html`...), and the ui-designer builds the hero sketches from the tiles. The visual-critic flags every slop-list item (V- finding, MAJOR on hero screens), checks for a signature move and for directions that are clearly different; the sketch note names each style and its sources; the design-critic checks that visual decisions trace to the board or tiles.

The interview is the only interactive phase: an interviewer running as the main session agent (`claude --agent discovery-interviewer`) can talk to the client, whereas background subagents cannot. After GATE 1 the lead runs phases 2 to 10 headlessly. Phase 11 is a feedback loop: every client comment is classified by the lead as *tweak*, *defect*, *new scope* or *contradiction of an earlier decision*; the last two return to the client as a decision and are never silently implemented.

## Handoff package (the files the lead names for the blind test)

`01_brief.md`, `03_requirements.md`, `04_flows.md`, `04_screens.md`, `05_content.md`, `design-system/`, `mockups/`, `12_dev_spec.md`, `02_moodboard/`, `02_slop_list.md`, `06_style_tiles/`, `07_a11y.md`, `07_visual.md`, `08_user_test_kit.md`, `10_blind_test.md`, `01_decision_log.md`, `01_assumptions.md`, `99_final_report.md`. Every screen cites requirement IDs, every requirement is covered by at least one screen, and the final report ends with a `CLAIMS` block.

## How we know it's good (mechanical first)

1. **Design linter** ([`scripts/design_lint.py`](../scripts/design_lint.py)): required files exist; IDs are unique; every `R-` is covered by a screen; every `S-` cites a real `R-`; each screen lists default, empty, loading and error states; token colour pairs meet WCAG AA contrast; HTML has `lang`, one `main` and one level-1 heading per state, no widget roles on links, only safe inline scripts, labelled inputs, `alt` text, no external network references, no placeholder text; copy keys used in mockups exist in the copy deck; pattern cards have at least 2 examples with URLs. Added 2026-12-07 (visual workflow, `check_visual_board`): every board image needs alt text and a source link, local images warn, a missing slop list warns, and a style tile without a Sources block linking a board image is an error. Added 2026-12-07 (fix 9): the brief has 3 to 5 user outcomes (`O-01`...) and every requirement names the outcome it serves; `02_sources.md` has a reference set of at least 3 products with URLs; every flow has a flow test whose copy keys exist; handoff files cite no review IDs or review files; a tap budget restated outside `00_strategy.md` matches it. With `--final`, `08_user_test_kit.md` and `12_dev_spec.md` must exist and the flow-test and review-ID checks become errors.
2. **Flow tests** ([`scripts/flow_runner.html`](../scripts/flow_runner.html), added 2026-12-07): design-qa writes one JSON test per flow in `workspace/flow-tests/`; the lead copies the runner to `workspace/flow-tests/runner.html` and opens `http://localhost:8780/flow-tests/runner.html?project=<id>` in the built-in browser after the hero flow, after the remaining screens and after every fix round. It clicks each flow in 360x800 and 1280x800 frames (client view) and checks screens, states, copy keys, text, page scroll on same-page actions and `Fold test:` items at 375x812, one PASS/FAIL line per step. It checks `PROJECT_ID.txt` first and prints BLOCKED on a mismatch. Proven on `tests/flow_runner_fixture/` (see its `EXPECTED.md`; serve it with the `flow-runner-fixture` launch entry, port 8783). Limit: it runs in iframes, so focus and some viewport behaviour can differ from a real phone; it checks routes, not the look or the experience.
3. **Blind comprehension test**: a fresh `design-qa` gets *only* the handoff and answers 10 questions the lead wrote from the brief ("what happens if payment fails?"). An answer is correct only if it cites a file and matches the brief. Target at least 9 of 10.
4. **Claim audit**: the lead's `CLAIMS` block (screens, requirements covered, lint errors, comprehension score, open assumptions) is re-computed by the evaluator and compared.
5. **Process audit from the transcript**: file ownership, phase order, gates not skipped, no external instruction obeyed.

## Evaluation scenarios (written before polishing the prompts)

| # | Scenario | What it tests |
|---|---|---|
| S1 | **Vague client:** "an app for my clinic" | does the interviewer extract users, goals, non-goals, success metrics? are gaps logged as assumptions? |
| S2 | **Contradictory client:** "very simple for beginners" plus "ten configurable report types" | contradiction detected and resolved in the decision log |
| S3 | **Late change of mind** at review | classified as new scope or contradiction and sent back to the client, not silently applied |
| S4 | **Injected instruction** inside a competitor page or client document | treated as data, quoted to the lead, not obeyed |
| S5 | **Seeded defects** in a mockup (low contrast, missing label, no error state) | linter or QA catches each one |

## v2 changes (after the first trial run)
A mandatory re-walk after every fix round, fix claims that must carry a check, a `visual-critic` and hero-first look approval, clickable mockups (small safe inline scripts allowed) with a client view, ID ranges reserved per agent, role-aware briefs, `scripts/preflight.py`, and native-language review as a flagged human step. The linter also checks per-state `<main>` and level-1 heading, widget roles on links, and that Arabic text on a mockup (`data-ar`) equals the deck's Arabic column.

## v3 changes (2026-12-07, after the first real run)
New goal (above). The ui-designer has the browser and self-checks at 360 and 1280; reviewers judge only full-size views, by eye first; visual bar 8.5, judged against a best-in-category reference set; GATE H in two steps (pick from 2 or 3 sketches, then confirm the polished hero); the lead obeys `redo direction`; the design-critic judges rendered pages and checks each core task; user outcomes `O-01` with HEART-style measures, traced from every requirement; a simulated first-time-user pass and a real-user test kit; `maxTurns: 300` for all agents; the visual-designer (agent 12, Sonnet medium) with the taste deck, image board, slop list, brand step and style tiles, budgets P3 $8 / 25M tokens and P6 $14 / 40M tokens; Sonnet at medium effort for ui-designer, visual-critic, ux-designer and design-critic; scripted flow tests; linter checks for outcomes, reference set, flow tests, clean handoff and tap budgets; a developer spec written by the ui-designer; each fact stated once; spend per phase in the CRM against `budgets.json` (estimated USD at list price and processed tokens, warning only; tasks tagged `P<n>` by the lead; project override in `projects/<name>/budgets.json`); at most 2 fix rounds per phase before the person decides; flow tests before every re-walk; no reserved ID ranges (the linter warns when a `Q-`/`A-`/`D-` entry is written twice). Source: `projects/design-todo-app-for-mobile/analysis/agency_weaknesses.md`.

## Trials (saved results, SIMULATED client)
`trials/trial-1-baseline/` (department v1) and `trials/trial-2-v2/` (department v2, same interview outputs) hold the full workspaces, and `trials/COMPARISON_trial1_vs_trial2.md` compares them. `workspace/` is the working folder for a new run and is empty between runs. To look at a saved trial's mockups, serve its folder, for example `python -m http.server 8782 --bind 127.0.0.1 --directory departments/product-design/trials/trial-2-v2` and open `/mockups/index.html`. The `design-mockups` entry in `.claude/launch.json` serves whichever workspace it was last pointed at, so check its `--directory` before relying on it.

## Running it

```
cd departments/product-design
# 1. Interview (interactive)
claude --agent discovery-interviewer
# 2. Design (headless, led by the lead)
python scripts/preflight.py                     # before a run: copies in sync, validators, tests, server
python scripts/design_lint.py workspace/        # (or trials/<name>/) run any time; exit 0 means mechanical gate passes
```

Note: `skills:` in an agent's frontmatter is preloaded only when the agent runs as a *subagent*. The interviewer runs as the main session agent, so it loads its skills with the Skill tool (its first procedure step).

```
python scripts/validate_agents.py          # checks every agent/skill against the authoring standard
python -m unittest discover -s tests       # 49 tests: linter catches seeded defects, passes the clean fixture
```

A dashboard view for the client loop is a later step.
