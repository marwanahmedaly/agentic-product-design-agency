# 08_rewalk_final.md - Mode R final re-walk (TRIAL 2, SIMULATED client)

Owner: design-qa. Date: 2026-12-04. http://localhost:8780/mockups/ . Own browser tab, closed; viewport reset. Task counts are simulated, not user tests.
Claims verified against the lead's brief and the defect text in 08_rewalk_part1.md / part2.md (I found no round-2 owner claim list among the files I read). Stopped on the coordinator's turn-limit message.

Method limits: courier C-20 path, sign-ins, lookups for W-72/F-24 and the 360 pass used real clicks and typing. Much of the hub batch, found, assign, handover and register walks used DOM clicks on visible in-product controls with field values set by script. Some starting points were opened by URL (marked). I cleared this tab's sessionStorage during the run to get a fresh sample. window.print was overridden in the tab.

## Results
| item | verdict | what was seen |
|---|---|---|
| W-70 / C-20 manager path | verified | omar at 360: NE-070418, Delivered, Amount is different, typed 200 and "qa zebra reason", Save, Sign out; layla at 1280: Cash reconciliation shows Omar due 425, collected 375, "50.00 CUR short at the door", typed reason; S-21 and S-22 table carry it; header lookup NE-070418 (value set by script): S-09 "due 250.00, collected 200.00, 50.00 CUR short" with reason. See W-100, W-101 |
| W-72 | verified | samir: phone search, NE-070377, header lookup NE-070435: heading NE-070435, "Received at office" |
| W-74 | verified | 18 of 20: register one hub parcel, Back to batch: "19 of 20", not received 1; shortfall form 20 / 19 / 1. Also 1 of 3 on a new batch |
| W-75 | verified | Batch sent 3, received 1: late parcel gives missing 1; correct count 3 to 2: missing 0, Closed, correction line and late line both kept |
| W-80 | not fixed | Partly fixed. Found note "found note zebra" kept on S-09. Shortfall claims kept when going Home, Open hub shortfalls, record, late, correction. But after Finish, "Open shortfall record", Register late parcel (19/20 batch): record showed sample wording ("driver states 20 parcels...", "18 parcels counted...") although received was 19. The success page URL carried empty claims. Seen once; that run had one browser Back between record and late parcel |
| F-04 step 2 Start batch | verified | S-12#state-empty (by URL), count 4, Start batch: "0 of 4 received". See observation below |
| F-04 step 7 Print labels | verified | "Print labels for this batch" shows "Label sent to printer" and "Print label again". Mock state only: no window.print call was counted, so no browser dialog was shown |
| W-77 / F-24 | verified | samir: lookup NE-070411, "Edit details": S-03 "This is not available for your role", reason and "Go to my home", which opens clerk home. Typed-URL gap remains (accepted limit): S-20.html as clerk session renders manager cash screen, header "Layla Karim" |
| W-71 | verified | S-20 base: Omar 25.00 short at hand-in, reason value "25 missing at hand-in" (read from page) |
| W-76 | verified | Manager records NE-070435 found: "Recorded by Layla Karim at 18:20", URL keeps mgr, "Assign parcels" offered |
| W-78 | verified | S-09#state-to-return (by URL), Record handover to sender (script focus and click): focus moves to the question paragraph |
| W-90 | verified | S-30 at 360 (by URL), Sign out tapped: "You are signed out" |
| W-91 | verified | NE-070412: 11:58 on S-29 and S-33; NE-070418: 12:20 on both; no "Recorded offline" on S-33 |
| W-92 | verified | One outcome recorded, Confirm handover, Tick all, Confirm received: "Handover confirmed." |
| V-22 | verified | Seen only: S-29 at 360 and S-09 at 1280, values aligned under labels. 768 and S-09 at 360 not checked |

W-45 (courier session expiry / offline triggers): not tested in this run; remains listed as an accepted static-prototype limit per 00_plan.md. Not counted.

Observation, not counted (may be caused by my storage clearing): starting a batch of 3 in a tab that had already run a batch showed "19 of 3 received" on the started state; the next screens showed 1 of 3. A clean start showed 0 of 4.

## Tasks
| task | budget | actual | result |
|---|---|---|---|
| T1 open parcel by ID | 2 + typing | 2 (click field, Enter) | pass |
| T2 register walk-in and print | 6 + typing | 5 (Register, Walk-in, Zone, COD, Save and print label) + browser print confirm assumed = 6 | pass (print assumed) |
| T3 delivered COD, courier list, 360 | 4 taps | 3 | pass |
| T4 assign 3 parcels | 6 | 5 (3 ticks, courier, Assign) | pass |
| T5 close the day (C-20 data) | 5 beyond hand-ins | 2 (Check and close, Close day and lock; hand-ins prefilled) | pass |

## New defects
| ID | sev | screen, width | what and how to reproduce | owner |
|---|---|---|---|---|
| W-100 | MAJOR | S-21, 1280 | After the C-20 path, header and table say 50.00 CUR short at the door, but section "Differences at the door" says "No differences at the door.", directly above the irreversible "Close day and lock" | ui-designer |
| W-101 | MINOR | S-09 doorstep, 1280 | Lookup of NE-070418 shows status, short history and door line; no recipient, address or cash card visible on screen | ui-designer |
| W-102 | MAJOR | S-09 to S-06, 1280 | samir: lookup NE-070435 (received at office), "Edit details": opens "Edit parcel NE-070412" prefilled with another parcel's data | ui-designer |
| W-103 | MINOR | S-12, 1280 | While signed in as Samir, hub batch header says "Signed in as Nada Hassan"; a clerk's count correction is signed "Layla Karim" | ui-designer |
| W-104 | MINOR | S-06 late, 1280 | Late-parcel form offers "Save and register next" and "Back to batch"; F-26 step 3 says "Save and print label". Pressing it does lead to S-07 and back to the record | ui-designer; ux-designer |

## Viewed-states log
"text" = page text read by script, no screenshot.
| screen state | width | how | observation |
|---|---|---|---|
| client.html | 360 | url | styled |
| S-01 default, signing in, signed out | 360, 1280 | click | banner |
| S-27 default, recorded, handover confirmed | 360 | click | W-92 |
| S-28 default | 360 | click | Tick all |
| S-29 default 412, 418; non-cod 411; success 412, 418 | 360 | click, browser Back | times |
| S-30 default 412, 418 | 360 | click; 412 also url | W-90 |
| S-31 default 418 | 360 | click, typed | 50.00 short |
| S-33 default | 360 | click | Not sent: 2 |
| S-14 default | 1280 | click/url | problem list |
| S-20 door data | 1280 | click | C-20 |
| S-20 base | 1280 | click, text; clerk typed URL, text | W-71, F-24 gap |
| S-21 door data | 1280 | click, scroll | W-100 |
| S-22 success | 1280 | click, text | locked |
| S-09 doorstep | 1280 | lookup | W-101 |
| S-09 summary 070377, unassigned 070435, sms-failed 070412, not-received 070411 | 1280 | click/lookup | W-72, F-24 |
| S-09 missing | 1280 | click, text | |
| S-09 success (found) | 1280 | click | W-76 |
| S-09 to-return | 1280 | url, click | W-78 |
| S-10 phone results; missing | 1280 | typed; click, text | |
| S-11 found | 1280 | click, script | saved |
| S-06 edit (070412) | 1280 | click | W-102 |
| S-06 default, hub, late | 1280 | click; late screenshot | W-104 |
| S-07 default (T2), late | 1280 | click | label sent |
| S-03 edit | 1280 | click | refusal |
| S-05 default | 1280 | click/url | |
| S-12 default, empty, started, shortfall, success, print, list, record, record-late, correct | 1280 | click/script; empty by url | W-74, W-75, W-80 |
| S-15 default, success | 1280 | click, script, text | assigned 3 |

Not checked: other states and screens, Arabic, 768, systematic console sweep (console errors read at the end were from my own injected scripts).

## Summary
owner claims: 15, verified: 14, not fixed: 1, cannot verify: 0, not tested: 0, new defects: 5 (0 BLOCKER, 2 MAJOR, 3 MINOR). Tasks within budget 5/5. Verdict: fail (W-100, W-102 MAJOR open; W-80 partly open).
