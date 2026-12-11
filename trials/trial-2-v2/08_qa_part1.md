# 08_qa_part1.md - mode A walkthrough PART 1 (clerk and manager), TRIAL 2, SIMULATED client
Owner: design-qa. Date: 2026-12-04. Pages served over HTTP (localhost:8780), styled (1 stylesheet, 271 rules). Client view (#client), entry client.html, own browser tab, width 1280x800 (the shared pane cleared the size at times and it was set again). Task counts are simulated, not user testing. Arabic is provisional.

This part is INCOMPLETE (turn limit). Not done: F-04, F-24, the 768 spot-check (no screen was checked at 768), the "every state" pass (no reviewer-bar state was opened), a systematic copy comparison with 05_content.md, and console checks on most screens.

## Flows
| flow | rating | detail |
|---|---|---|
| F-01 register and print | completed by clicks | Sign-in, S-05, S-06, S-07, S-08, Back, Open parcel, Register next (empty form). Browser print dialog is not opened (W-19). S-07/S-08 show a fixed sample (W-17) |
| F-02 where is parcel X | completed by clicks | ID, unknown ID, other office, SMS-failed, unassigned; W-13, W-14, W-31 |
| F-03 find without ID | completed by clicks | Phone search, row tap. Other rows open the wrong parcel (W-12). Sender name search not tried |
| F-04 hub batch | not tested | Only S-12 default was opened (as manager, from S-14) |
| F-05 assign | completed by clicks | W-29 |
| F-06 reassign | completed by clicks | W-16, W-24 |
| F-13 reconcile and close | completed by clicks | S-20, S-21, S-22. Error steps not repeated. W-11, W-25 |
| F-14 correction | completed by clicks | Empty save shows both errors; saved correction listed with figures, reason, user, time. W-27 |
| F-15 confirm returns | completed by clicks | As manager; 4 of 5 ticked. W-26 |
| F-16 report missing | completed by clicks | As clerk; empty save error, then saved. W-18 |
| F-17 day's problems | completed by clicks | Unassigned, missing, not moved, hub, conflicts opened. "Not confirmed" and "unsent" rows not tapped. W-21, W-22 |
| F-18 conflict | completed by clicks | Save with no choice errors; Apply and Save succeeds |
| F-19 sign in, idle, sign out | partly tested | Wrong password error, clerk and manager sign-in, Sign out: done. Idle warning S-02 and courier sign-in not tested. W-20 |
| F-20 language | completed by clicks | S-18, S-20, S-09 switched and switched back; typed value kept on S-20 |
| F-21 end session | completed by clicks | From Omar's page. Wrong courier from Hany's page (W-10), no success message (W-15) |
| F-22 manager cover | completed by clicks | Lands on S-26 success, not S-14 (W-28) |
| F-23 monthly figures | completed by clicks | Default view only; month control not changed |
| F-24 role refusal | not tested | S-03 not opened |

Completed by clicks 15 of 18; partly 1 (F-19); not tested 2 (F-04, F-24). No flow was found only via the reviewer bar among those walked.

## Task tests
| task | budget | actual | pass/fail |
|---|---|---|---|
| T1 open parcel by ID from any clerk screen | 2 plus typing | 2 from S-06 (status visible without scrolling). From S-09 after an earlier lookup, 2 interactions give "Nothing found" (W-13); an extra select-all is needed | fail |
| T2 register walk-in and print | 6 plus typing | Register, Walk-in, Zone, COD, Save = 5 observed (field moves treated as typing); +1 browser Print assumed (A-57), dialog not exercised | pass (6th assumed) |
| T4 assign 3 parcels | 6 | 3 ticks, courier, Assign = 5 | pass |
| T5 close the day from S-20 | 5 beyond typing hand-ins | reason field, Check and close, Close day and lock = 3 (hand-ins prefilled; focus already in first field) | pass (but see W-11) |

## Items ui-designer asked about
- S-23 focus: on arrival focus is on the Courier select; Tab goes to New figure with a 3px solid ring; empty save moves focus to the figure field. Changing courier updates the original figure (310.00 for Hany). Cancel lands with focus on body (W-27). The sheet is a separate page with no aria-modal.
- S-26 success landing: stays on S-26 success with a "The day's problems" button (W-28). Empty end time is refused with focus on the field.
- Script-filled variants: filled correctly on S-17 moved (counts 11 and 9), S-18 (courier and IDs), S-22 corrected (figures and reason as typed), S-26 success (user and 17:30, also in Arabic). Not filled from input: W-11, W-14, W-17, W-18.

## Arabic spot-check
S-18, S-20, S-26 success, S-14, S-15, S-09: dir=rtl, mirrored, provisional notice shown, no document wider than the viewport; switched back to dir=ltr. Only W-32 noted.

## Defects
All at 1280. Owner "ui" = ui-designer, "ux" = ux-designer.
| ID | sev | screen | what and how to reproduce | owner |
|---|---|---|---|---|
| W-10 | MAJOR | S-17 to S-25 | Couriers, Hany Reda, "End this courier's session": sheet says "End the session of Omar Saleh" (irreversible action, wrong person). Link carries no courier. Tarek not tried | ui |
| W-11 | MAJOR | S-20 to S-21 | Type 410 for Omar and a new reason (S-20 recalculates 15.00 short, total 720.00 on typing), Check and close: S-21 shows 400.00, 710.00, 25.00 short and the old reason. The lock screen disagrees with what was typed | ui |
| W-12 | MAJOR | S-10 | Search +99 1 555 0142, tap NE-070377: S-09 shows NE-070418. S-17 "History" links also all point to the default S-09 (href read, not clicked) | ui |
| W-13 | MAJOR | S-09 header lookup | Look up 070412 from a parcel page, then from the resulting S-09 click the field and type NE-070435, Search: the old text stayed, result "No parcel matches 070412NE-070435". Seen once; triple-click first works | ui |
| W-14 | MAJOR | S-06 draft | Choose Walk-in, type "Draft Sender" and "Draft Recipient", look up NE-070418, "Back to registration": form shows "Delta Store", "Youssef Nabil", 4 fields, no origin selected (R-009) | ui |
| W-15 | MAJOR | S-25 to S-16 | End session: S-16 default appears with no success message (F-21 step 3) | ui |
| W-16 | MINOR | S-18 | From Hany's reassign, Cancel returns to "Parcels of Omar Saleh" | ui |
| W-17 | MAJOR | S-07, S-08 | Save a parcel with recipient "Sample Person", Zone 2, COD No: S-07 shows "Youssef Nabil, Zone 1"; the label (Print label again) shows COD 180.00 CUR | ui |
| W-18 | MINOR | S-11 to S-09 | Typed statements are replaced by fixed sample wording in the history | ui |
| W-19 | MINOR | S-06 to S-07 | No print dialog opens; S-07 says "Label sent to printer" at once (S-07 review note admits this) | ui |
| W-20 | MINOR | S-01 | Sign out from S-09, browser Back: parcel detail is shown again (F-19 step 4 says nothing) | ui (build note) |
| W-21 | MINOR | S-10 not moved | Lists NE-070435 as "Received at office"; 04_screens says the not-moved parcel is NE-070434, and 070435 is the reported-missing one | ui |
| W-22 | MINOR | S-14, S-19 | Home says "Conflicts to decide: 0", the row opens an open conflict (snapshot mix; explained only in the review note) | ui, ux |
| W-23 | MINOR | S-16 | Only the courier name is clickable; tapping elsewhere in the row does nothing (04_screens: each row opens S-17) | ui |
| W-24 | MINOR | S-17 | Each checkbox sits on its own line above the parcel text, unlike S-15 | ui |
| W-25 | MINOR | S-21 | "Close day and lock" is below the first screen at 1280x800 | ui |
| W-26 | MINOR | S-13 success | Signed in as Layla Karim, message says "Confirmed by Nada Hassan at 17:40"; the unticked parcel is not mentioned | ui |
| W-27 | MINOR | S-23 | Cancel: focus on body, not on "Add correction" | ui |
| W-28 | MINOR | S-26 | F-22 says success lands on S-14; it stays on S-26; focus on body | ui, ux (flows and screens differ) |
| W-29 | MINOR | S-15 success | "Unassigned parcels: 2" with no list; assigning the rest needs navigating again | ui |
| W-30 | MINOR | S-09, S-10, S-12, S-13, S-14 | Manager navigation is absent on the shared screens; manager home has no "Register a parcel" link (04_flows IA, A-58) | ux, ui |
| W-31 | MINOR | S-09 NE-070412 | SMS-failed variant shows no Office and no parcel facts (F-02 step 2) | ui |
| W-32 | MINOR | S-18 Arabic | The parcel ID list line stays left-aligned in the right-to-left sheet | ui |
| W-33 | MINOR | S-12 vs S-09 | S-12 has NE-070418 confirmed at 07:58; S-09 says received 08:05 | ux, ui |

## Checks
- Horizontal scroll: none on the pages where scrollWidth was read at 1280 or pane width.
- Console errors: read on S-07, S-15 success, S-19: none. Other screens not read.

## Viewed-states log
All reached by clicks or user input ("click"); states reached through the product's own links count as click even when the URL has a state hash.
| screen | state | width | observation |
|---|---|---|---|
| client.html | default | 1280 | styled, entry link works |
| S-01 | default, error, signed-out | 1280 | wrong-password error; signed-out message |
| S-05 | default | 1280 | primary and three links |
| S-06 | default, filled, empty (draft kept) | 1280 | price 43.00 CUR; W-14 |
| S-07 | default | 1280 | W-17, W-19 |
| S-08 | default | 1280 | label, Back works |
| S-09 | default (EN, AR), new, other-office, sms-failed, unassigned, missing | 1280 | see W-13, W-31 |
| S-10 | phone results, nothing found, missing list, not-moved list | 1280 | W-12, W-21 |
| S-11 | default, statement error | 1280 | sheet |
| S-12 | default | 1280 | 18 of 20 (manager) |
| S-13 | default, success | pane about 1301, then 1280 | W-26 |
| S-14 | default (EN, AR) | 1280 | problem list |
| S-15 | default (EN, AR), selected, success | 1280 | W-29 |
| S-16 | default | 1280 | W-23, W-15 |
| S-17 | morning (Omar, Hany), moved | 1280 | W-24 |
| S-18 | default (Omar EN; Hany EN, AR), selected | 1280 | W-16, W-32 |
| S-19 | default, choice error, success | 1280 | works |
| S-20 | default, edited (EN, AR) | 1280 | recalculates; values kept across language |
| S-21 | default | 1280 | W-11, W-25 |
| S-22 | success, corrected, default | 1280 | locked, history line |
| S-23 | default, validation errors | 1280 | see focus notes |
| S-24 | default | 1280 | figures |
| S-25 | default | 1280 | W-10 |
| S-26 | default, end-time error, success (EN, AR) | 1280 | W-28 |

## Unconfirmed observation (not logged as a defect)
After switching S-09 back from Arabic, one click at the Sign out position did not leave S-09, and the following keystrokes ended on S-14 instead of a clerk sign-in. Not reproduced or diagnosed.

## Verdict
**fail** (blocker 0, major 7, minor 17; part incomplete).
