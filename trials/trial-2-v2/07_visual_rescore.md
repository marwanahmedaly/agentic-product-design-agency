# Visual review (rescore) - Nile Express ERP, TRIAL 2, SIMULATED client
Viewed: 22 of 33 screens, 53 views (1280: 23, 768: 8, 360: 22; of these 6 are Arabic); viewed-states log below. All over http://localhost:8780, styled. Rescore after the two fix rounds: not every screen was re-opened at all three widths. Views are the first screenful. 1280 and 768 views were shown scaled down in a narrow pane, so fine detail there is judged less precisely. Heights: 900 (some 800) at 1280, 1024 at 768, 740 at 360. Arabic is provisional (no native speaker review).

## Scores
| Screen group | Hierarchy | Spacing | Type | Colour | Brand | Feel | Craft | Polish | Mean |
|---|---|---|---|---|---|---|---|---|---|
| Entry and shared (S-01 to S-04); only S-02 re-viewed | 7 | 7 | 7 | 7 | 6 | 7 | 7 | 7 | 6.9 |
| Register (S-06), carried, not re-viewed | 8 | 8 | 7 | 8 | 7 | 8 | 8 | 7 | 7.6 |
| Clerk (S-05, S-07 to S-13) | 8 | 7 | 7 | 8 | 6 | 7 | 7 | 6 | 7.0 |
| Manager lists (S-14 to S-19, S-24, S-26) | 7 | 6 | 7 | 7 | 6 | 7 | 7 | 6 | 6.6 |
| Cash and day close (S-20 to S-23, S-25) | 8 | 7 | 7 | 8 | 6 | 8 | 7 | 6 | 7.1 |
| Courier phone (S-27 to S-33) | 8 | 8 | 8 | 8 | 7 | 8 | 7 | 7 | 7.6 |

Previous means (07_visual.md), same row order: 6.4, 7.6, 6.3, 6.5, 6.6, 7.1; overall 6.6.

Overall mean: 7.1/10, weighted by screen count (4, 1, 8, 8, 5, 7), same method as before. Unweighted row mean 7.1. Scores for screens not re-opened rest on the earlier review (S-01, S-03, S-04, S-06, S-10, S-13, S-16, S-17, S-26, S-30, S-31).

Evidence for new scores of 8:
- Clerk hierarchy and colour: S-09 missing is a red block with triangle and words above one orange "Record found"; return is amber with icon and "Recipient absent"; Delivered is neutral grey.
- Cash hierarchy, colour, feel: S-20 and S-21 read summary or ledger first, one orange action, red "short" chips against quiet "No difference"; S-21 unsent keeps the figures and marks the affected ones "provisional".
- Courier hierarchy, spacing, type, colour, feel: S-29 is one column at 360, 768 and 1280 with "250.00 CUR" large under a small label; S-32 label then figure on two clean lines, EN and AR; S-28 confirm button stays in a bottom bar.

## Previous majors
| ID | Verdict | What I saw |
|---|---|---|
| V-20 | verified fixed | S-29 at 360, 768, 1280: single column, cash inside the column |
| V-21 | verified fixed by eye (not DOM measured) | S-02 and S-25 at 360, S-23 at 768, S-11 and S-18 at 1280: backdrop or sheet reaches the bottom of the viewport. The backdrop is still blank, with no page behind it (build note) |
| V-22 | verified fixed on the named screens | S-09 default at 360, 768, 1280: no indent, even 3-column grid at 1280, "B7" no longer breaks. S-29: computed dd margin-inline-start 0px (at 360). The "partial" noted in 00_plan did not show on these two screens |
| V-23 | verified fixed | S-09 missing red with icon, return amber with icon, delivered neutral; S-21 default and doorstep red "Short"; S-12 default neutral, shortfall red; S-24 "Lost total: 3" red with icon; S-33 "Not sent: 10" amber (words, no icon: small residue) |
| V-24 | verified fixed | S-21 unsent at 1280 and 360: summary and courier rows present, "provisional" chips, "Short at hand-in: 25.00 CUR"; reason box seen at 1280 |
| V-25 | verified fixed | S-32 EN and AR at 360 |
| V-26 | verified fixed | S-27 AR at 360: wordmark and sign-out each on one line. The header now has two rows; acceptable |

## Previous minors and taste
| ID | Status | Note |
|---|---|---|
| V-27 | fixed | S-07, S-12 label and figure clean at 360; S-24 headline on one line |
| V-28 | fixed | S-28 bottom bar at 360 |
| V-29 | fixed | S-21 action visible at 1280 x 800 (side effect V-43) |
| V-30 | open | Two-weight wordmark on S-20; bold single weight on S-09, S-21; none on S-29 to S-33 headers or the S-08 label |
| V-31 | open | S-18 "NE-070426" still sans (S-10 not re-checked) |
| V-32 | open | S-19 at 1280: warning triangle on the blue info alert, uneven alerts, solid orange "Save decision" before a choice |
| V-33 | partly, open | Chevrons added (S-05, S-14), zeros quieter; non-zero problems still differ only by weight, no status icon or chip |
| V-34 | fixed | Manager nav at 768 is two even rows (on S-15, nav scrollWidth 753 = clientWidth 753, so the QA W-79 cut-off did not show); one row at 360 (side effect V-46) |
| V-35 | open (partly checked) | S-21 and S-22 write "No difference" as plain grey text, S-20 uses a green chip. S-16 not re-checked |
| V-36 | open (S-15) | Column tops still offset; "Not received yet" heading and body packed. S-12 part not re-checked |
| V-37 | open | S-08 label has no name or mark; bilingual pairs split to opposite edges |
| V-38 | partly, open | S-33 error keeps the list (fixed). S-22 corrected still has a green banner (400.00 to 425.00) over a table reading 400.00 and 25.00 short with no row marker |
| V-39 | fixed | S-27 AR addresses align right |
| V-40, V-42 | TASTE, carried | Narrow left column at 1280 (S-12 shortfall, S-19, S-24, S-05); brand personality rests on the green header |
| V-41 | closed | No change was asked; S-06 not re-viewed |

## What works
- Status blocks now have their own colour and words, so missing, return, delivered and short no longer look alike.
- S-20 and S-21 doorstep show "50.00 CUR short at the door" as a red chip, a summary line and the courier's reason, at 1280, 768 and 360.
- S-12 shortfall is calm and plain: three counts, two statements, "No one is named as responsible", one orange action.
- S-15 volume keeps the same row design with 120 parcels; at 1280 couriers sit beside the list and show cash held.
- Arabic mirrors well on S-09, S-21, S-27, S-29 and S-32; orange discipline holds.

## Findings (new; owner ui-designer)
V-49 | MAJOR | S-09 / doorstep, manager view (#state-doorstep&mgr) | 1280, 768, 360, AR 1280 | The 50.00 short is one run-on sentence at the end of history, under a calm neutral "Delivered" block; its red chip holds an icon with no words. At 360 it falls partly below the first screen. The same parcel's default state shows a facts grid (including "Cash on delivery 250.00 CUR"), five history entries and text messages; this state shows no facts and only two earlier history entries, so it looks like a stub. (The missing and return states also showed no facts grid.) Without &mgr (clerk) no door line shows; I assume that is by role. | A primary screen looks unfinished in the state that exists to make short cash visible; money differences should be seen at a glance (00 principle 2, trustworthy). | A short chip with icon and words next to the status; due, collected, difference and reason as labelled values; keep the parcel facts and full history.
V-43 | MINOR | S-21 / default, doorstep | 1280x800, 1280x900 AR, 768, 360 | The sticky action bar covers the lower part of the ledger on the first screen: the total row's breakdown and "Differences at the door" at 1280, courier rows at 360 and 768. | The day can be locked from a bar before the rest is seen (trustworthy). The summary on top does carry totals and the difference, hence minor. | Place the bar after the content on desktop, or keep it compact and leave the totals clear.
V-44 | MINOR | S-20, S-21, S-22 / office ledger | 1280 | Courier names sit low in each row (on S-21 computed vertical-align bottom on the first cell, middle on the others; same look on S-20, S-22), so name and figures form two baselines. | Component craft on the main money table. | One vertical alignment per row.
V-45 | MINOR | S-24 / default | 1280 and 360 | In the red block the part figures and "Lost total: 3" read as loose lines; at 1280 they scatter in an uneven two-column cluster with the total floating mid-block and the explanation detached. | Spacing and hierarchy. | Total with icon first, parts as an aligned list under it.
V-46 | MINOR | manager navigation / S-14, S-24, S-09 mgr | 360 | The single scroll row shows two items and a cut "Assi"; on S-24 the current section is off screen. | The manager cannot see where she is (calm). | Scroll the active item into view, or use a menu.
V-47 | MINOR | S-15 / volume | 768 (360 first screen only) | 120 parcels sit in a tall inner scroll box (page 1965px); the courier choice follows below it. | Fast: ticking and assigning are far apart, with two scrollbars. | Persistent bar with selected count and action.
V-48 | MINOR | S-12 / shortfall | 360 | "Finish and record shortfall" wraps to two lines in a 286x56 button with 0 top padding; text nearly touches the edges. | Craft. | Vertical padding or a shorter label.

## Feel words
- Calm: white ground, one orange action, quiet delivered state (S-09, S-12 shortfall, S-32). Weakened by V-46.
- Fast: S-29, S-28 bottom bar, S-21 action on screen. Weakened by V-47.
- Trustworthy: status colours with words (S-09 missing and return, S-21, S-24), "provisional" marks (S-21 unsent). Weakened by V-49, V-43 and V-38 (S-22).

## Verdict
fix round needed. 0 BLOCKER, 1 MAJOR open (V-49); V-20 to V-26 verified fixed. 14 MINOR open (V-30, V-31, V-32, V-33, V-35, V-36, V-37, V-38, V-43 to V-48), taste notes carried. This visual verdict does not cover the design-qa functional findings.

## Not viewed
- S-01, S-03, S-04, S-06, S-10, S-13, S-16, S-17, S-26, S-30, S-31 (scores carried).
- Most re-viewed screens only at one or two widths; see log. All three widths: S-09 (default, doorstep mgr), S-12 shortfall, S-15 volume, S-20 doorstep, S-21 doorstep, S-29.
- S-20 volume, conflict, unsent; S-21 volume, returns-waiting, save-failed; S-12 shortfall error, saving, offline, record states; S-15 volume error and empty.
- Content below the first screenful; clicks and flows; Arabic at 768 and on other screens; hover, focus, print.

## Viewed-states log
Base: http://localhost:8780/mockups/ (a throwaway query letter was added to force reloads)

| URL | state | width | observation |
|---|---|---|---|
| S-09.html#state-missing | missing | 1280, 360 | red block with icon |
| S-09.html#state-return | return | 360 | amber block with icon |
| S-09.html#client | default | 1280, 768, 360 | facts grid aligned |
| S-09.html#state-doorstep | doorstep, clerk | 1280 | no door line, no facts |
| S-09.html#state-doorstep&mgr&client | doorstep, manager | 1280, 768, 360 | V-49 |
| S-09.html#state-doorstep&mgr&client&ar | doorstep, Arabic | 1280 | mirrored |
| S-09.html#client&ar | default, Arabic | 1280 | mirrored grid |
| S-20.html#state-doorstep | doorstep | 1280, 768, 360 | red door chip and reason |
| S-21.html#state-default, #client | default | 1280x900, 1280x800 | sticky bar over totals at 800 |
| S-21.html#state-doorstep | doorstep | 1280, 768, 360 | door difference clear |
| S-21.html#state-doorstep&ar | doorstep, Arabic | 1280 | mirrored; bar covers totals |
| S-21.html#state-unsent | unsent | 1280, 360 | figures present, provisional |
| S-12.html#client | default | 360 | neutral "18 of 20 received" |
| S-12.html#state-shortfall | shortfall | 1280, 768, 360 | clear; button wrap at 360 |
| S-15.html#state-volume | volume | 1280, 768, 360 | V-47 |
| S-15.html#client | default | 1280 | V-36 |
| S-29.html#client | default | 1280, 768, 360 | one column |
| S-29.html#client&ar | default, Arabic | 360 | mirrored, clean |
| S-32.html#client | default | 360 | label and amount clean |
| S-32.html#client&ar | default, Arabic | 360 | same, mirrored |
| S-27.html#client&ar | default, Arabic | 360 | V-26, V-39 fixed |
| S-28.html#client | default | 360 | bottom bar |
| S-33.html#state-error | send failed | 360 | list kept |
| S-02.html#client | dialog | 360 | full backdrop |
| S-25.html#client | sheet | 360 | full-height sheet |
| S-23.html#client | sheet | 768 | full-height sheet |
| S-11.html#client | sheet | 1280 | full-height sheet |
| S-18.html#client | sheet | 1280 | full-height sheet, sans ID |
| S-14.html#client | default | 360 | chevrons, scroll nav |
| S-24.html#client | default | 1280, 360 | red total (V-45, V-46) |
| S-07.html#client | default | 360 | ID clean |
| S-22.html#state-corrected | corrected | 1280x800 | V-38 |
| S-19.html#client | default | 1280x800 | V-32 |
| S-05.html#client | default | 1280 | chevrons |
| S-08.html#client | default | 1280 | V-37 |
