# 00_plan.md — Nile Express ERP, core slice (TRIAL RUN)

Owner: design-lead. Date: 2026-12-03.

## Trial status (read first)
- GATE 1: recorded as SIMULATED in `01_brief.md` (waived for the trial by project owner Marwan Aly). Brief carries that line; proceeding on that authority.
- GATE 2 (client approves `03_requirements.md`): **WAIVED FOR THE TRIAL** (cannot be done by a live client). Pipeline continues. Result is "awaiting client review".
- GATE 3 (client sign-off of mockups): **WAIVED FOR THE TRIAL**. Result is "awaiting client review".
- D-13 (simple vs configurable pricing) is UNRESOLVED. Trial default, proposed by requirements-analyst in the ambiguity log: "v1 = weight bands and three zones; configurable rules deferred as could-priority". All designers follow it. Needs a real client decision.
- Browser: if design-qa has no browser tool it reports `blocked`; the walkthrough is then recorded as NOT done.

## Scope (core slice only)
1. Clerk registers a parcel and prints a label. 2. Manager assigns parcels to couriers. 3. Courier mobile outcome and COD entry. 4. End-of-day cash reconciliation. 5. "Where is parcel X" lookup.
Out of this trial: finance cross-office view (U-4), SMS configuration, route planning, self-service tracking, pricing configuration.
Languages: English everywhere; RTL Arabic at least on courier screens and the lookup screen (lang/dir toggle or `-ar` variants listed in `04_screens.md`).

## Phases
| # | Phase | Owner | Inputs | Outputs | Gate / done-bar | Effort cap |
|---|---|---|---|---|---|---|
| 2a | Research | design-researcher | 01_brief, 01_decision_log | 02_patterns/, 02_sources.md | 6-8 products, evidence-backed cards | 1 pass, 1 revision |
| 2b | Research review | design-critic (mode A) | 02_patterns/ | 02_critique.md | no BLOCKER open | 1 revision |
| 3 | Requirements | requirements-analyst | brief, log, assumptions, patterns, critique | 03_requirements.md | D-13 in ambiguity log with default | 1 revision |
| GATE 2 | Client approval | human | 03_requirements.md | — | WAIVED for trial | — |
| 4 | UX | ux-designer | 03_requirements | 04_flows.md, 04_screens.md | every R-xxx mapped to a flow/screen | 1 revision |
| 5 | Content | content-designer | 04_*, brief | 05_content.md | EN + AR keys per element | 1 revision |
| 6 | UI | ui-designer | 04_*, 05_content | design-system/, mockups/ | `design_lint.py` 0 errors (run by lead) | 2 fix rounds max |
| 7 | A11y | accessibility-reviewer | mockups | 07_a11y.md | no BLOCKER | parallel with 8 |
| 8 | QA walkthrough | design-qa (mode A) | mockups | 08_*.md, evidence/ | needs browser; else `blocked` = NOT done | parallel with 7 |
| 9 | Critique | design-critic (mode B) | all | 09_critique.md | — | 1 pass |
| Fix | Fix rounds | owners per finding | findings | updated artifacts | linter re-run; max 2 rounds | 2 |
| 10 | Blind test | fresh design-qa (mode B) | handoff package only | 10_blind_test.md | comprehension >= 9/10 | 1 retry after fixes |
| 11 | Client review loop | design-lead | client feedback | 11_change_log.md | none available in trial; "awaiting client review" | — |
| GATE 3 | Client sign-off | human | — | — | WAIVED for trial | — |

## Status log
(updated by lead as phases complete)

- 2026-12-03 Phase 2a research done (design-researcher, 8 products, 7 cards, lint clean). Skills confirmed loaded via LOADED line.
- 2026-12-03 Phase 2b critique done (design-critic mode A): 0 BLOCKER, 3 MAJOR, 5 MINOR; fix round needed (C-01 handover gap, C-02 P-07 thin, C-03 P-06 over-rated).
- DEPARTMENT DEFECT LOG: critic's first Write of 02_critique.md failed ("no file-write access") with its own Write tool; a retry succeeded. Cause unknown (suspected transient permission handling for background subagents). Not worked around by the lead; the owner wrote its own file.
- 2026-12-03 Research fix round done (P-08 added; 8 cards; lint clean; all card URLs in 02_sources.md). P-07 and P-08 remain provisional.
- 2026-12-03 Phase 3 requirements done (requirements-analyst): 77 R (45 must / 29 should / 3 could), 17 open Q, 21 tagged low-evidence. Lead verified counts by script. GATE 2 WAIVED for trial; Q-01 (pricing), Q-06 (custody today), Q-07 (phone visibility) need real client decisions.
- PROCESS NOTES: analyst did not open P-01, P-06, P-07 (relied on critique); its LOADED line listed files not skills (lead's brief was ambiguous), so skill loading for this agent is unverified.
- 2026-12-03 Phase 4 UX done: 6 flows, 20 screens, 45/45 must covered, lint clean (lead ran it; UX designer has no shell, lead's brief wrongly asked it to).
- 2026-12-03 Phase 5 content done: 463 keys, 73 Arabic rows (S-03, S-16, S-18 only). Key names follow 04_screens.md keys (lead's brief convention conflicted; accepted).
- KNOWN GAP (must reach final report): R-067/R-069 (must) require every J1-J5 screen in Arabic and English; trial built Arabic for 3 screens only (lookup, courier list, courier outcome). Arabic never reviewed by a native speaker.
- FIX QUEUE: (a) analyst: add Q-18 currency, Q-19 courier setup contact, resolve R-056 all-offices reporting role; (b) decide on Arabic coverage (extend or narrow R-067 via client).
- 2026-12-03 Phase 6 UI done (ui-designer): 20 mockups + design system, 27 contrast pairs, lint 0 errors. Designer had not opened them in a browser. Lead verified styled rendering over HTTP.
- 2026-12-03 Phase 7 a11y done (accessibility-reviewer): 21 findings (0 BLOCKER, 5 MAJOR, 16 MINOR), verdict FAIL. Escalation: Arabic courier flow S-16 links to English-only S-19/S-20 (ties to known gap R-067). Robustness: mockup.css uses :has() for default state, blank on old browsers.
- FIX QUEUE (cumulative): a11y MAJORs A11Y-01..05 + minors; :has() fallback; reviewer-chrome in lang=ar pages; QA findings pending.
- DEPARTMENT DEFECTS: design-qa cannot save screenshots, so no evidence PNG pack (skill promised one). To fix in skill after trial.
- 2026-12-03 Phase 7-8 done: a11y (0B/5M/16m, fail); QA walkthrough parts 1-3 clerk/manager/courier: 2M+9m, 7M+7m, 8M+8m, all FAIL; design-qa could not save screenshots.
- 2026-12-03 Phase 9 critique done (design-critic mode B, code + reports only, no browser): 1 BLOCKER (C-01 Arabic only 3/20 screens vs R-067/R-069), 10 MAJOR, 9 MINOR. Verdict line says "8 MINOR" (typo, true count 9; critic has no Edit tool). Critic's grep matched 00_plan.md outside its input list (disclosed, not used).
- FIX ROUND 1 order: analyst (R-062 vs R-023, Q additions) -> ux -> content -> ui -> lint/a11y/browser re-check. Arabic BLOCKER stays OPEN: needs a real client decision (extend or narrow R-067/R-069); not fixed in trial.
- 2026-12-03 Fix round 1 progress: requirements 84 R (49 must), 22 Q [verified]; UX 7 flows / 21 screens, 49/49 must covered, lint clean for UX files [verified by lead]; content 608 keys, 0 missing needed keys [verified by script].
- PROCESS NOTE: content-designer labelled its new product-name question "Q-22" but analyst already used Q-22 (session security) -> ID clash; final report calls the product-name question Q-23. Agents cannot see each other's new Q ids (no shared ID allocator).
- 2026-12-04 Re-verify done: QA regression 1 (clerk/manager: 18/25 fixed, 2 new MAJOR), a11y round 2 (0B/2M/14m, FAIL; 18/21 r1 fixed), QA regression 2 (courier: 11/16 fixed, 1 new MAJOR W-301).
- 2026-12-04 Fix round 2 (ui-designer, last allowed): 9 fixed, 2 partly, 2 not fixed (see 11_fixround2_ui.md). Lint 0 errors [verified by lead]. S-10 overlap checked in browser by lead. NOT re-walked by design-qa.
- 2026-12-04 Blind test: 10/10 by lead scoring against a key written beforehand (10_blind_test.md). Caveat: reader read prose docs, searched only 4 mockups.
- DEPARTMENT DEFECTS (cumulative): agents cannot save screenshots; no shared ID allocator (Q-22 clash); critic first Write failed; designer 'fixed' claims were wrong in 7 of 25 cases; lead briefs asked shell-less roles to run linter; ui-designer had no browser so visual bugs (W-200) shipped; linter cannot see per-state main/h1; no skill step to re-walk after the last fix round; QA double-checked at most 24-34 screenshots, toolbar states via script clicks.
