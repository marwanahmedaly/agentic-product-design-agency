# 10_blind_test.md - Blind comprehension test (mode B), TRIAL 2 (SIMULATED client: Nile Express)
Owner: design-qa. Date: 2026-12-04. Fresh reader. No browser used. This tests the handoff text, not the mockups.
"Default (Q-xx)" means a proposed default of an open question, not a client decision.

## Answers
| Q | Answer | Cite |
|---|---|---|
| Q1 Due 250, collected 200, handed in 200 | No, the day does not read as no difference. The hand-in difference is 0, but the courier row shows 50 short at the door with the parcel ID and the courier's reason (including any typed note), highlighted in words. It also shows in the close check before confirming (no extra manager reason, A-35), in the closed day record, and in the parcel history (manager only, default Q-62). Office totals list doorstep short separately; differences are never netted. On S-20 the figures appear after the hand-in is typed (D-63). | R-035, R-036, R-037, R-038 (03_requirements.md); S-09, S-20, S-21, S-22, variant D (04_screens.md); cash.atDoor, cash.doorstep.line, close.doorstep.line, parcel.history.doorstep (05_content.md) |
| Q2 Parcel P reassigned while courier A was offline; A records delivered | The entry is kept in P's history, not dropped and not silently overwritten. A conflict is flagged: A is told in words (S-33), and the manager decides on S-19, "Keep the current holder" or "Apply the courier's outcome" (default Q-46). The entry stays either way, marked applied or not applied. Cash due and cash collected from the entry go on the reconciliation row of A, who recorded it, never the new holder's, flagged "in conflict", before and after the decision (the decision is then named). | R-029 (03_requirements.md); F-10 step 4, F-18 (04_flows.md); S-19, S-20, S-33, Q-46 (04_screens.md); sync.conflict, cash.conflictLine, cash.conflictLine.decided (05_content.md) |
| Q3 Hub batch of 20 finished with 18 confirmed | A shortfall form requires the hub's claim and the office's claim. One shortfall record is kept: sent 20, received 18, missing 2, both claims, who recorded it and when; it stays open until missing is 0, appears in the manager's problems, and the units are counted for the month recorded. No parcel ID is invented (default Q-23, count only) and no one is named responsible (default Q-90). Missing units cannot be assigned. | R-047, R-090 (03_requirements.md); F-04 step 6, F-26 (04_flows.md); S-12 (04_screens.md); hub.shortfall.neutralNote (05_content.md) |
| Q4 A missing parcel turns up | To save: kind ("Found" or "Reported in error"), current holder ("This office", or "A courier" plus which courier of this office), and a note. The original report with both claims stays in history; the new entry is added with user and time. Holder office gives "received at office" (assignable); holder courier gives "assigned, not confirmed". The parcel leaves the problem list and the missing count drops by 1. A courier cannot do this. | R-091 (03_requirements.md); F-25 step 4 (04_flows.md); S-11 found mode (04_screens.md); found.keepsReport, found.error.kind, found.error.holder, found.error.note (05_content.md) |
| Q5 Refused parcel confirmed back by the office | Status "returned to office", held by the office, earlier outcome shown, not assignable, awaiting the manager's decision. The manager can choose a new delivery attempt (status "received at office", assignable) or return to sender ("to be returned to sender", held by the office, not assignable). When an office user records the handover to the sender, it becomes "returned to sender". Until then the manager can change the decision with a new history entry; after a new-attempt decision, 04_flows.md limits switching back to while the parcel is not yet assigned. A clerk cannot decide. | R-049, R-092 (03_requirements.md); F-15 step 3, F-27 steps 3-5 (04_flows.md); S-09 actions by state (04_screens.md) |
| Q6 Edit a hand-in amount after closing | No. No control changes it. The manager can use "Add correction": new figure plus required reason. The history keeps original figure, new figure, reason, user and time; the hand-in difference is recalculated. | R-043 (03_requirements.md); F-14 (04_flows.md); S-22, S-23 (04_screens.md); closed.locked, correction.reason (05_content.md) |
| Q7 Courier tap budget, delivered with expected cash | Maximum 4 taps from the list, and no typing when the amount collected equals the expected amount. The design uses 3: parcel row, "Delivered", "Collected exactly <amount>, save". The amount is visible before the last tap (shown amount confirmed by tap is default Q-19). | R-023 (03_requirements.md); F-08 step 4, budget table (04_flows.md); S-30 (04_screens.md); confirm.delivered.exact (05_content.md) |
| Q8 Minimum courier tap target; is 44px enough | 48 by 48 CSS px for every tappable control, including header, language, back, link and choice controls (default Q-17, assumption A-42). No, a 44px component minimum does not satisfy it; the courier size overrides it. The tokens set a larger courier value (56px, primary 72px), see note below. | R-032 acceptance 2, A-42 (03_requirements.md); "Rules across screens" (04_screens.md); components.md rule line and "Courier size override"; tokens.css, tokens.json |
| Q9 Office PC session times out | A warning appears first (60 seconds before 10 minutes idle, default Q-16); any input or "Stay signed in" extends. If ignored, the session ends, the registration in progress is discarded, the sign-in screen shows no parcel data, and browser Back shows no parcel, phone or cash data. A different user then sees an empty registration. | R-009, R-064 (03_requirements.md); F-19 steps 2-3 (04_flows.md); S-01, S-02 (04_screens.md); session.warn.body, signin.info.sessionEnded (05_content.md) |
| Q10 Two clerks, one shared login | No. Each person signs in with their own identity and every action is recorded under it, including on shared PCs. No shared or generic login exists; two clerks registering in turn on one PC produce two history entries with the two names. | R-063 (03_requirements.md); F-19 step 1 (04_flows.md); 04_screens.md, "Shared sample data" (every user signs in as themselves) |

## Package note (not blocking)
Courier target size is stated with two numbers: "at least 48px" (R-032; components.md) and `--tap-courier: 56px` / `"tap-courier": 56` (tokens.css, tokens.json). 56 satisfies the 48 minimum, so Q8 is unaffected; the passages read do not say which size a builder should use.

## Result
answered=10 not_answerable=0

## Files opened (all under workspace/)
- 01_brief.md (full)
- 04_flows.md (full)
- 04_screens.md (full)
- 03_requirements.md (keyword search plus selected line ranges)
- 05_content.md (lines 1-140 plus key searches)
- design-system/components.md (full)
- design-system/tokens.css (lines 45-59 plus keyword search)
- design-system/tokens.json (keyword search)

Not opened: .scratch/, 00_plan.md, 07_/08_/09_ reports, anything under ../trials, mockups.
