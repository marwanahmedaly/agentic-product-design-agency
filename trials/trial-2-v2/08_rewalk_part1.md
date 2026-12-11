# Re-walk part 1 (mode R, clerk and manager, TRIAL 2, SIMULATED client)

Owner: design-qa. Date: 2026-12-04. http://localhost:8780/mockups/ , 1280x800 (one pass at 768x1024). Verdicts: verified | not fixed | cannot verify | not tested. Task counts are simulated, not user tests.
Method: "by clicks" means mostly DOM clicks on in-product controls with field values set by script. Actually typed: S-20 hand-in and reason (W-11), the header lookups (W-12, W-13), the hub shortfall claims. "bar" = opened by reviewer-bar hash or URL.

## Results
| item | verdict | what was seen |
|---|---|---|
| C-20 doorstep display on S-20, S-21, S-22, S-09 | verified | S-20#state-doorstep (bar): Omar due 425, collected 375, handed 375, "50.00 CUR short at the door", hand-in "No difference", NE-070418 reason "recipient had only 200". "Check and close" then "Close day and lock": S-21 (incl. "Differences at the door" line) and S-22 carry the same. S-09#state-doorstep (bar): due 250, collected 200, 50 short, reason, Omar 12:20 |
| C-20 manager click path without S-30/S-31 | not fixed | Sign in layla, S-14, Cash reconciliation: base sample only (425 collected, no door difference). No in-product link found to the doorstep data (grep of mockups: only S-19 links into another S-20 variant, state-conflict). W-70 |
| W-10 | verified | Hany Reda row, End session: S-25 "End the session of Hany Reda". Tarek not tried |
| W-11 | verified | Typed 410 + "rewalk reason alpha": S-21 and S-22 show 410, total 720, 15.00 short, same reason |
| W-12 | verified | S-10 phone search, NE-070377 opens NE-070377 (short view). S-17 History hrefs now parcel-specific (read, not clicked). Regression W-72 |
| W-13 | verified | Lookup 070412, click field, type NE-070435: field held only NE-070435. See W-72 for heading |
| W-14 | verified | S-06 walk-in draft, lookup NE-070418, "Back to registration": all typed fields, walk-in, zone 2, COD No restored |
| W-15 | verified | S-16 "Session of Hany Reda ended..." |
| W-17 | verified | "Sample Person", Zone 2, COD No: S-07 and S-08 label show them, "No cash to collect" |
| F-04 hub batch | not fixed | S-05 "Hub batch in progress 18 of 20", S-12, Register next hub parcel, S-06 "parcel 19 of 20", Save and register next (form cleared, "20 of 20", focus on sender), Back to batch, Finish, shortfall form, claims, success, record. Walkable, but Back to batch still says 18 of 20 (W-74) |
| F-04 step 2 Start batch; step 7 print batch labels | not tested | sample opens mid-batch; print button not pressed |
| F-24 role refusal | not fixed | After signing in as samir, S-20 by URL (the flow's "old link") renders manager cash figures, header "Layla Karim"; S-03 never appears. S-03 itself (bar) says "Assigning parcels is for the office manager", button "Go to my home" (not pressed). W-77 |
| F-19 idle warning | cannot verify | Search of mockups found no idle timer; links to S-02 not found outside index. S-02 (bar): "Still there?", 60 seconds text, focus on "Stay signed in"; that button went to S-05. Expiry to S-01 not exercised |
| C-21 shortfall | verified | Record shows 20 / 18 / missing 2 with a hub and an office statement (fixed sample wording, not what was typed, W-80); "Register late parcel", S-06, S-07 NE-070441, back: missing 1, late line with user and time; "Correct the count" 20 to 19 saved with reason and user. Defect W-75. S-24 figure following the late arrival: cannot verify (static, shows 2) |
| C-23 day two | verified | S-14 "Returned, awaiting decision: 5", S-10, S-09 NE-070415 "Returned to office"; Start new delivery attempt: "attempt 2", history kept, Assign parcels link. Return to sender opens "To be returned to sender"; Record handover, Confirm: "Returned to sender", Layla Karim 18:30 (handover run from #state-to-return by URL). Carry-over: S-17#state-carried (bar) "Carried over from 2026-12-04". Courier S-27 not in scope; NE-070415 on S-15 not checked |
| C-24 found | verified | S-14 Reported missing, S-10, S-09 NE-070435, Record found, S-11 (Found, This office, note), Save: "Received at office", original report, both statements and a found entry kept (typed note replaced by sample note, W-80). S-14/S-24 counts following: cannot verify (static). W-76 |
| A11Y-01 focus after state change (S-12, S-13, S-15) | verified | S-12 success and record: focus on H1; shortfall form: first textarea; S-13 success: H1; S-15 success: H1. See W-78 |
| A11Y-01 on S-19, S-26, S-29 | not tested | |
| A11Y-02 date/month field | verified | S-22 date and S-24 month: change to empty period and back, focus stays on the visible field, value kept. Fired by script; segmented keyboard typing not exercised |
| 768 pass S-09, S-14, S-20 (S-09, S-20 doorstep state) | verified | document scrollWidth = clientWidth on all three; S-20 turns into cards; no overlap seen. W-79 |
| W-31 (not in brief, seen in passing, not counted) | verified | NE-070412 shows office and parcel facts |

## Flows by clicks (touched)
Completed 7 of 9: F-01, F-02, F-13 (base sample), F-21, F-25, F-26, F-27 (carry-over part and handover entry by bar/URL). Partly: F-04. Not completable: F-24.

## Task budgets (simulated)
| task | budget | actual | result |
|---|---|---|---|
| T1 open parcel by ID | 2 + typing | click field, Search/Enter = 2; but a lookup made from a short parcel view shows the record under another parcel's ID (W-72), so the right parcel is not reliably shown (same path class that failed T1 in part 1) | fail |
| T2 register walk-in and print | 6 + typing | Register (link seen on S-05, not clicked this walk), Walk-in, Zone, COD, Save = 5; browser Print assumed as 6th, no dialog opens | pass (partly assumed) |
| T4 assign 3 parcels | 6 | 3 ticks, courier, Assign = 5; success shown | pass |
| T5 close the day | 5 beyond typing hand-ins | base: reason field, Check and close, Close day and lock = 3; doorstep variant: 2 | pass |

## New defects
| ID | sev | screen | what and how to reproduce | owner |
|---|---|---|---|---|
| W-70 | MAJOR | S-14, S-20, S-09 | Prototype gap: C-20 doorstep difference reachable only by #state-doorstep | ui |
| W-71 | MINOR | S-20 base | Omar reason "note of 50 not found" beside a 25.00 short | ui |
| W-72 | MAJOR | S-09 | Open #state-summary for NE-070377 (S-10 phone results), then header lookup 070435: "Received at office" record under heading "Parcel NE-070377" (fresh #state-unassigned says NE-070435). Reproduced twice | ui |
| W-73 | MINOR | S-06 hub/late | Tab title stays "parcel 19 of 20" after heading moves to 20; late-parcel form is also headed "parcel 19 of 20" | ui |
| W-74 | MAJOR | S-06 to S-12 | Save 19th hub parcel, Back to batch: still "18 of 20", and Finish records 18 received, 2 missing | ui |
| W-75 | MAJOR | S-12 record | After a late parcel (missing 1), correct count 20 to 19: the late-parcel history line disappears, and "Missing now" stays 1 and Open, although 19 sent = 18 received + 1 late should give 0 / closed. ("Originally sent 20" staying is per F-26.) Hub and office statements are also not shown in the late and corrected views | ui |
| W-76 | MINOR | S-11 to S-09 found | Signed in as manager, entry says "Recorded by Samir Adel"; success URL drops mgr; only action offered is "Report missing" (no assign) | ui |
| W-77 | MAJOR | S-20, S-03 | F-24 not completable (prototype gap): clerk opening a manager URL sees figures, never S-03 | ui |
| W-78 | MINOR | S-09 to-return | "Record handover to sender" opens the inline question; focus not moved to it (BODY on fresh load, stays on H1 in-flow) | ui |
| W-79 | MINOR | office nav, 768 | Manager navigation is cut off ("Confirm r...") and needs sideways scrolling | ui |
| W-80 | MINOR | S-12 record, S-09 found | Typed shortfall claims ("Hub claim rewalk", "Office claim rewalk") and found note ("found behind shelf rewalk") are replaced by fixed sample wording (same class as W-18) | ui |

## Viewed-states log
| screen state | width | how | observation |
|---|---|---|---|
| client.html | 1280 | url | styled |
| S-01 default | 1280 | url | sign-in layla and samir work |
| S-14 default | 1280, 768 | click/url | problem list; W-79 at 768 |
| S-20 default | 1280 | click/url | table, Omar 25 short, W-71 |
| S-20 doorstep | 1280, 768 | bar | 50 short at door |
| S-21 default, doorstep | 1280 | click | figures carried |
| S-22 doorstep, success, default, empty | 1280 | click; default/empty url+field | locked record |
| S-09 doorstep | 1280, 768 | bar | door line |
| S-09 summary 070377, sms-failed 070412, unassigned, default | 1280 | click/url | W-72 |
| S-09 missing, success(found), returned, attempt, to-return, returned-sender | 1280 | click; some url | see C-23, C-24 |
| S-10 phone results, awaiting, missing | 1280 | click | lists shown |
| S-16 default, session-ended | 1280 | click/url | message shown |
| S-17 Hany morning, Omar default, carried | 1280 | click/url/bar | carried line |
| S-25 Hany | 1280 | click | correct name |
| S-06 default, empty(draft), hub, late | 1280 | url/click | W-73 |
| S-07 default, late | 1280 | click | saved data shown |
| S-08 label | 1280 | click | saved data |
| S-05 default | 1280 | url/click | batch in progress shown |
| S-12 default, shortfall, success, record, correct, record-late, record-corrected | 1280 | click | W-74, W-75, W-80 |
| S-11 found | 1280 | click | original report shown |
| S-13 default, success-partial | 1280 | url/click | focus H1 |
| S-15 default, success | 1280 | url/click | assigned 3 |
| S-24 default, empty | 1280 | url/field | focus kept |
| S-02, S-03 | 1280 | bar | see F-19, F-24 |

Not checked: Arabic, 360 (other agent), courier screens, systematic console sweep (the one console error read at the end came from my own injected script, not the mockup).

Rows rated (W-31 excluded): 20 = verified 14, not fixed 3, cannot verify 1, not tested 2.
owner claims: 20 rows, verified: 14, not fixed: 3, regressions (all new defects): 11 (0 BLOCKER, 5 MAJOR, 6 MINOR). Verdict: fail (MAJOR defects open).
