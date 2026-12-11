# 00_plan.md - Nile Express ERP core slice (TRIAL 2, SIMULATED client, department v2)
Owner: design-lead. Date: 2026-12-04. Input reuse: 01_brief.md, 01_decision_log.md, 01_assumptions.md, 01_interview_transcript.md, intake/ are the GATE 1 outputs of trial 1, reused unchanged (the interviewer was not changed in v2). Everything from research onward is rebuilt from scratch. Trial 1 results are stored outside the workspace and are not available to agents.

## Trial status
- GATE 1: SIMULATED (brief line present). GATE 2, GATE H (look approval), GATE 3: WAIVED for the trial by project owner Marwan Aly, recorded here; result is "awaiting client review".
- Lead runs as the main session (browser steps need an app session).
- Scope (same as trial 1): 1 clerk registers and prints label; 2 manager assigns to couriers; 3 courier outcome and COD (mobile); 4 end-of-day cash reconciliation; 5 "where is parcel X". Out: finance cross-office view, SMS configuration, route planning, self-service tracking, pricing configuration. Languages: English plus Arabic/RTL.

## Reserved ID ranges for new Q-, A-, D- ids (protocol rule)
| Agent | Q | A | D |
|---|---|---|---|
| discovery-interviewer (done) | Q-01..09 | A-01..A-29 | D-01..D-29 |
| requirements-analyst | Q-10..Q-39 | A-30..A-49 | D-30..D-49 |
| design-researcher | Q-40..Q-44 | A-50..A-54 | - |
| ux-designer | Q-45..Q-64 | A-55..A-74 | D-50..D-79 |
| content-designer | Q-65..Q-74 | A-75..A-84 | D-80..D-89 |
| ui-designer | Q-75..Q-84 | A-85..A-94 | D-90..D-99 |
| reviewers (a11y, visual, qa, critic) | none; findings use A11Y-, V-, W-, C- ids | | |

## Phases (v2 order)
| # | Phase | Owner | Output | Gate |
|---|---|---|---|---|
| 1 | Strategy | lead | 00_strategy.md | done |
| 2a/b | Research + critic A | researcher, critic | 02_* | no BLOCKER |
| 3 | Requirements | analyst | 03_requirements.md | GATE 2 waived |
| 4 | UX | ux-designer | 04_*.md | all must covered |
| 5 | Content | content-designer | 05_content.md | |
| 6a | Visual direction + hero screens (2-3) | ui-designer | 06_visual_direction.md, design-system/, mockups hero | |
| 6b | Hero review | visual-critic + design-qa | 07_visual_hero.md, 08_hero.md | GATE H waived; redo if mean < 7 |
| 6c | Remaining screens | ui-designer | mockups/ | lint 0 errors |
| 7 | A11y, QA, visual review (parallel) | a11y, qa, visual-critic | 07_*, 08_* | |
| 8 | Critique B | critic | 09_critique.md | |
| 9 | Fix round(s), max 2 | owners | updated files | claims need checks |
| 10 | Mandatory re-walk | qa + visual-critic | 08_rewalk.md, 07_visual_rescore.md | never skipped |
| 11 | Blind test | fresh qa | 10_blind_test.md | >= 9/10 |
| 12 | Final report, change log | lead | 99_final_report.md, 11_change_log.md | |

## Status log
- 2026-12-04 Trial 1 snapshot saved to trials/trial-1-baseline (58 files, diff-verified). Workspace reset. Preflight READY. All 11 agent types listed incl. visual-critic.
- 2026-12-04 Research done (9 cards, 8 products visited, 5 visual refs) and critic A (0B/5M/4m); research fix round done, all 9 C- findings answered [researcher-reported; lint 0 errors verified by lead]. Lead reserved Q-90..Q-99 for lead-assigned ids: Q-90 = custody accountability question (hub says sent, office says not received).
- 2026-12-04 Requirements done: 89 R, 59 must (lead counted below) ; Arabic scope stated as all screens for clerk/manager/courier (Q-11). GATE 2 waived.
- 2026-12-04 UX done: 24 flows, 33 screens (one set for EN+AR, D-50), 59/59 must covered, budget table T1 2/2, T2 6/6 (zero spare), T3 3/4, T4 5/6, T5 3/5 [designer-reported; lint of UX files clean, lead-verified; only 'no mockup yet' errors]. Cross-ref slips R-018, R-029, R-017 vs Q-23 queued for analyst. Screens grew 21->33 because Arabic scope is all screens.
- 2026-12-04 Content done: copy deck EN+AR, 522 keys per linter (agent claimed 487; lead's linter count is authoritative), 521 with Arabic (1 glossary row), all Arabic rows 'provisional' (Q-68 human review needed). Linter upgraded during use (a v2 gap found by running it): camelCase keys were invisible to the key check; added data-ar check so Arabic text on mockups must equal the deck. 32 tests pass.
- 2026-12-04 Visual direction + hero screens S-06, S-20, S-30 built (24 states) [ui-designer-reported; lint clean on hero files, lead-verified]. Visual-critic hero review: mean 7.4/10 (S-06 6.9, S-20 7.4, S-30 7.8), 0B/3M/6m + 2 taste notes -> fix round, no redo (mean >= 7). GATE H waived (simulated client, project owner).
- 2026-12-04 Hero fix round V-01..V-09 applied by ui-designer (claims in .scratch/design-lead/fix_claims_hero.md, unverified). First design-qa hero walk was cut off by an API usage limit and wrote nothing; relaunched in a new lead session (same brief).
- 2026-12-04 Model note for the trial comparison: every trial 2 agent run in the earlier lead session used claude-sonnet-5-5 (checked in the agent transcripts). One hero-QA retry started on Opus 5.5 and was stopped by the project owner before writing any report. From here on the session and all agents run on Sonnet 5.5.
- 2026-12-04 Hero QA (design-qa, Sonnet): V-03..V-09 verified, V-01 and V-02 NOT fixed; new W-01 MAJOR (S-20 hand-in field unreadable <=1080px), W-02..W-06 minor. Task tests partial pass (T2 6/6, T3 3/4, T5 4/5, assumed taps for unbuilt screens) [reported by design-qa]. Second hero fix round sent to ui-designer.
- 2026-12-04 Hero fix round 2: W-01..W-06 changed by ui-designer, not browser-verified. D-94 recorded: compact two-zone register form with Zone in column A (note: column B now shorter than A in S-06 default at 1280; for visual-critic). New screens should copy S-20's fill(). Lint 30 errors, all "no mockup file" [lead-verified]. Narrow design-qa re-walk sent.
- 2026-12-04 Narrow hero re-walk 2: W-01..W-06 verified by browser measurement; new W-07 MINOR on S-06 (stale "Missing" banner/error after typing and choosing Walk-in) carried into the roll-out brief. Hero phase closed. UI roll-out of 30 screens sent to ui-designer.
- 2026-12-04 UI roll-out done: 33/33 screens, lint 0 errors 0 warnings [lead-verified]; browser_verified=0. Deck gaps queued for content-designer: denied.body.generic role names, S-25 session-ended message, S-09 lookup-denied body, fuller correction-mode line, S-21 {difference} text built in script, lang.toggle.aria/lang.announce unused. UX owner queries: S-26 success landing (F-22), S-17 added morning state. Sample-data inconsistencies noted by ui-designer. Phase 7 started: a11y + QA parallel, visual review after QA (shared browser).
- 2026-12-04 Phase 7 results [reviewer-reported]: a11y 0B/7M/11m (static, WCAG 2.1 AA; Q-17 proposes 2.2 AA + 48px, client decision); QA part1 (clerk/manager, partial: F-04, F-24, part of F-19, 768 not tested) 15/18 flows, 7M/17m; QA part2 (courier 360) 7/8 flows, 0B/8M/12m; visual mean 6.6/10, 0B/7M/13m/3 taste. S-06 GET form privacy note from a11y. Visual-critic left its own browser tab open (close denied by permission classifier). QA part2 closed one pre-existing tab it had not opened (file view of S-27). Critic B sent.
- 2026-12-04 Critic B: 1 BLOCKER (C-20 short cash invisible to manager), 12 MAJOR, 7 MINOR (static, 21/33 screens opened). FIX ROUND 1 starts. Order: requirements-analyst -> ux-designer -> content-designer -> ui-designer. Client confirmations (Q-12, Q-14, Q-17, Q-23, Q-27, Q-30, Q-53, U-4): no client available in this simulated trial; design on the proposed defaults, record each as an assumption, list in final report as needing client decision. Q-17: keep WCAG 2.1 AA as the audited bar but meet R-032 48px courier targets.
- 2026-12-04 Fix round 1: requirements done (R-090..R-093 new, A-34..A-42 simulated client assumptions); UX done (no new screens, budgets T1 2, T2 6, T3 3, T4 5, T5 3 on paper); content done (~174 new keys, retired keys). UI fixes in two passes: A = new requirements/UX/copy states, B = a11y, visual and QA defects.
- 2026-12-04 UI fix pass A done: lint 0 errors [lead-verified]; 13 findings changed, not verified; unfinished mode states (S-06 edit/late, S-09 variant R, S-12 shortfall states, S-15 V120 failed) carried into pass B. Pass B sent.
- 2026-12-04 UI fix pass B done (after a usage-limit interruption and resume): lint 0 errors [lead-verified]; 26 majors changed, V-22 partial; 29 items unfinished, mostly minors; all "changed, not verified". Mandatory re-walk started: QA clerk/manager, QA courier, visual rescore.
- 2026-12-04 Re-walk 1: courier 13 verified, W-45 not fixed, 5/6 flows, 4 new minor. Clerk/manager 14 verified, 3 not fixed (C-20 manager path, F-04, F-24), 5 new MAJOR (W-70, W-72, W-74, W-75, W-77), 6 minor; T1 failed (W-72). Lead decision: static prototype must still show the C-20 manager path and F-24 refusal by in-product clicks (fix); W-45 session expiry accepted as static-prototype limit. FIX ROUND 2 (last allowed) sent to ui-designer.
- 2026-12-04 Fix round 2 done: lint 0 errors [lead-verified]; 6 majors changed, not verified; unfinished 1 (F-24 typed-URL step, Q-76, prototype limit). Final re-walk + visual rescore started.
- 2026-12-04 Final re-walk 14/15 verified, new W-100 and W-102 (MAJOR); visual rescore 7.1, V-49 MAJOR; blind test 10/10 [lead scored]. Fix-round cap reached: ESCALATED needs-human. Final report, change log and trial comparison written.
