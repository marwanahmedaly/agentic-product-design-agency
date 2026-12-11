# Visual review (full) - Nile Express ERP, TRIAL 2, SIMULATED client
Viewed: 33 screens x 3 widths (360, 768, 1280) in default state = 99 views, plus 22 other states, 6 Arabic views and 1 scrolled view = 128 views; viewed-states log below. All over http://localhost:8780, styled. Default views used `#client`, except S-29 at 1280, seen as `#state-default`. `#state-*` views are the review view (a collapsed Review button sits at the end of the page). Most views are the first screenful only. Viewport heights: 740 at 360, 1024 at 768, 900 (S-01 to S-26) or 800 (S-27 to S-33 and state views) at 1280. Where a pixel number is given it comes from a DOM query or is read from a full-size screenshot (marked "about"). Hero fixes already verified are not re-opened.

## Scores
| Screen group | Hierarchy | Spacing | Type | Colour | Brand | Feel | Craft | Polish | Mean |
|---|---|---|---|---|---|---|---|---|---|
| Entry and shared (S-01 to S-04) | 7 | 6 | 7 | 7 | 6 | 7 | 6 | 5 | 6.4 |
| Register, approved pattern (S-06) | 8 | 8 | 7 | 8 | 7 | 8 | 8 | 7 | 7.6 |
| Clerk (S-05, S-07 to S-13) | 7 | 6 | 6 | 7 | 6 | 7 | 6 | 5 | 6.3 |
| Manager lists (S-14 to S-19, S-24, S-26) | 7 | 6 | 7 | 7 | 6 | 7 | 6 | 6 | 6.5 |
| Cash and day close (S-20 to S-23, S-25) | 7 | 7 | 7 | 7 | 6 | 7 | 7 | 5 | 6.6 |
| Courier phone (S-27 to S-33) | 8 | 7 | 7 | 8 | 7 | 8 | 7 | 5 | 7.1 |

Overall mean: 6.6/10, weighted by screen count (4, 1, 8, 8, 5, 7). The unweighted mean of the six rows is 6.75. The hero review gave 7.4 for three screens before their fixes. The two figures are not like for like: the 30 rolled-out screens are plainer and less finished than the heroes.

Evidence for scores of 8:
- S-06 hierarchy, spacing, colour, craft, feel: two zones in one card at 1280, one orange Save, green tick segments, price line directly above Save, errors tied to fields.
- Courier hierarchy, colour, feel: S-29 and S-30 at 360 have one large orange button per screen, outlined alternatives, and the amount in about 44px deep green.

## What works
- Orange discipline held through the roll-out. In the views opened I saw one orange button per state, or none where the action is disabled (S-13, S-15, S-18, S-28). Calm is visible.
- Fast: S-05 "Register a parcel" is the one large target. S-29 puts "Delivered" under the amount.
- Trustworthy: short differences are red chips with icon and words on S-20, S-21, S-22 and S-31. S-25 states "This cannot be undone." S-31 error says it was not saved. S-27 offline says the list is kept.
- The courier column at 768 and 1280 is a coherent centred phone layout (except V-20).
- Arabic mirrors on S-09, S-14, S-21, S-27, S-29 and S-32, with the provisional notice under the header (see V-22, V-25, V-26 and V-39 for defects within those views). S-21 switched to Arabic and back left only the toggle label in Arabic (DOM check).

## Findings
All owners: ui-designer unless stated.

V-20 | MAJOR | S-29 / default | 768 and 1280 | "250.00 CUR" runs out of the phone column: money right edge 673 against column edge 602 at 768, and 921 against 851 at 1280. Details switch to two columns inside a phone-width column. 360 is fine. | The cash figure is the trust item on this screen and looks broken. | Keep the courier column single-column at every viewport width, or give cash its own full row.
V-21 | MAJOR | S-02, S-11, S-18, S-23, S-25 / default | 360, 768, 1280 | The grey backdrop and sheet stop short of the bottom, leaving a white slab: sheets end at y=687 of 900, the S-02 dialog backdrop at 777 of 900. The same is visible at 360 and 768. | Five overlays look unfinished, including cash correction and ending a session. | Make backdrop and sheet fill the full viewport height. The backdrop is also a blank field with no page behind it and no wordmark; note that for the build.
V-22 | MAJOR | S-09 and S-29 / default | 360, 768, 1280 | Every value under a label is indented 40px (computed margin-inline-start of `dd` on S-09 is 40px; S-29 shows the same shape). Labels and values form a zigzag, and on S-09 at 1280 the details float in uneven columns with the address breaking before "B7". | These are the "where is parcel X" screen and the courier parcel screen. It reads as browser-default markup (craft, trustworthy). | Remove the default indent, align value under label, and set the S-09 details in an even grid with a wider address cell.
V-23 | MAJOR | shared summary block: S-09 / missing, return, default; S-21 / default; S-24; also S-12, S-33 | 360, 768, 1280 (S-09 states at 1280) | One pale-green block with deep-green text carries every big figure or status, whatever it means: "Reported missing", "Recipient absent" and "Delivered" look identical on S-09; S-24 shows "Parcels reported missing: 1" in it; S-21 shows "25.00 CUR short" in it on the close-the-day screen; S-33 "Not sent: 10" and S-12 "18 of 20 received" use it too. | Opposite meanings look the same. 06 section 2 reserves surface-green for success, and section 7 rule 7 allows green only when the figure is final. Lost parcels and cash differences are the client's main pains. | Make the shared block neutral by default and tint it by status only when the status is the message (danger for missing or short, warning for return or unsent), with icon and word.
V-24 | MAJOR | S-21 / unsent | 1280 | The page asks the manager to "Close day and lock" with no courier rows, expected, handed-in or difference figures at all. Only a floating chip "Expected : provisional" (stray space before the colon) and a reason box remain. | An irreversible cash action with the money hidden contradicts "differences in money always visible" (00 principle 2). | Keep the summary and rows in this state, mark the affected figures provisional, and add the reason box below. ux-designer to confirm if the omission is intended.
V-25 | MAJOR | S-32 / default, EN and AR | 360 | "Collected so far:" is set at figure size inside the sum block and breaks into "Collected so / far:" then the amount. Arabic breaks the same way. The block takes about 200px of the 740px screen. | The one number the courier needs is not ranked above its label (hierarchy, polish). | Small label, large amount only.
V-26 | MAJOR | S-27 / Arabic default | 360 | The courier home header wraps: "Nile Express" splits onto two or more lines and "تسجيل الخروج" onto two (DOM line count; seen in screenshot, header 74px). | Split wordmark on the first courier screen in a required language. The English header is fine. | Keep wordmark and Sign out on one line (nowrap, smaller gaps, or move the language switch).
V-27 | MINOR | S-07, S-12, S-24 / default | 360 | Same pattern as V-25: "Parcel ID / NE-070440", "18 of 20 / received", and "Parcels / reported / missing: 1" at display size. | Awkward wraps. | One shared label-plus-figure component.
V-28 | MINOR | S-28 / default | 360 | "Confirm received (0)" sits after 12 rows (page 1217px on a 740px screen). The first screen has no primary action, only "Tick all". | Fast: after Tick all the next step is off screen. | Keep the confirm button in a bottom action bar with its own space.
V-29 | MINOR | S-21 / default | 1280 x 800 and 900 | "Close day and lock" is at y=856 to 912: below the fold at 800 and cut at 900. A three-row all-clear checklist pushes it down. At 768 x 1024 it is visible. | Fast, desktop office PC. | Compress the checklist into one line, or put it beside the summary.
V-30 | MINOR | headers, many screens | all | Wordmark varies. Two-weight "Nile Express" (06 section 5) appears only on S-06 and S-20. Other office headers and sign-in use plain bold; S-27 uses regular. S-28 to S-33, the sheets and S-08 have none. | Brand expression; visible when moving from S-05 to S-06. | One wordmark component everywhere it appears.
V-31 | MINOR | S-07, S-10, S-18 / default | 1280 | Parcel IDs are in the sans face (computed system-ui) while S-09 and other lists use monospace. | 06 section 3: IDs in monospace so they are recognised at a glance. | Apply the ID style everywhere.
V-32 | MINOR | S-19 / default | 1280 and 360 | The blue information alert uses the warning triangle (`#i-alert`). The two alerts sit side by side with different tops and heights at 1280. The two choices look like plain buttons that wrap unevenly at 360. "Save decision" is solid orange before any choice, unlike S-13, S-15 and S-18. | Craft and consistency on a decision screen. | Info icon, stacked or equal-height alerts, the segmented choice with tick, same disabled rule.
V-33 | MINOR | S-14, S-05 / default | all | Navigation rows look like static text: no chevron, link colour or status icon. On S-14, problems and zero counts differ only by bold, and "Reported missing: 1" looks like any other row. | The day's problems should be seen at a glance (calm, trustworthy). | Add a row affordance, quiet the zeros, and give non-zero problems a status icon and chip.
V-34 | MINOR | manager navigation / S-14 to S-22, S-24, S-26 | 360 and 768 | At 768 "Cover for the manager" drops alone to a second row. At 360 the nav takes three rows, and header plus nav fill about 240px of 740. | Polish; heavy chrome. | A single scrollable row or a menu at narrow widths.
V-35 | MINOR | S-16, S-22 / default | 360 and 768 | Tables become tall one-column cards: at 768 most of each card is empty and couriers cannot be compared, unlike the two-column cards of S-20. S-22 writes "No difference" as plain text where S-20 and S-21 use the green chip, and its native date field shows 12/04/2026 against ISO dates elsewhere. | Spacing and consistency. | Reuse the S-20 card grid and chip; one date format.
V-36 | MINOR | S-15, S-12 / default | 1280 | S-15 courier list starts about 24px lower than the parcel list. "Not received yet" on S-15 and "Not received / Not received: 2" on S-12 are heading and body packed with no gap, and S-12 repeats itself. | Spacing rhythm. | Align column tops, add the standard gap, drop the repeated line.
V-37 | MINOR | S-08 / default | all | The label has no Nile Express name or mark. English and Arabic pairs are split to opposite edges, with the address mixed on one line. | The only physical brand object; scanning zigzags. | Add the wordmark and set bilingual pairs in a fixed two-line or two-column rule.
V-38 | MINOR | S-33 / error; S-22 / corrected | 360; 1280 | S-33 "Sending failed" removes the list and count of unsent outcomes just as it says the data is safe. S-22 corrected shows a green success banner (400.00 to 425.00) while the table still reads 400.00 and 25.00 short, with no row marker. | Trustworthy. | Keep the list in the error state; mark the corrected row and use a neutral note.
V-39 | MINOR | S-27 / Arabic | 360 | Address lines align to the left while ID, name and chip align right. | RTL mirror (P-07). | Isolate the address run but align the line to the start edge.
V-40 | TASTE | S-03, S-05, S-07, S-10, S-13, S-14, S-17, S-19, S-21, S-24, S-26 | 1280 | A left-aligned narrow column leaves the right third or more empty, while S-09, S-15, S-16, S-20 and S-22 fill much more of the width. 06 section 7b rule 4 allows narrow pages, but moving between the two feels like two layouts. | Consistency. | Agree two named page widths and keep each flow on one.
V-41 | TASTE | S-06 / default and states (D-94) | 1280 x 800 | Column B is shorter than column A: Save ends at y=513 by default against about 726 for the end of A. Acceptable. Save stays on the first screen in the measured states (error 638, offline 620, save-failed 595, hub 444), and the blank under Save is inside the card and reads as a finishing column. In the offline screenshot the Zone row of A is cut at the fold. | D-94 holds. | No change needed. If balance matters, Zone could move beside Weight, at the cost of a lower Save.
V-42 | TASTE | all | all | Continues hero V-11 (open, awaiting lead and client; not a new decision). Brand personality rests on the dark green header and small mark. The river line and orange dot appear in no work area apart from the S-30 route line, and list screens could belong to any product. | Brand expression 6 to 7. | A little more green structure (section heads, totals) without charts or tiles.

Checked, no finding: the S-06 sticky Save bar at 768 is opaque with a 1px top rule, in line with 06 section 7b rule 3.

## Feel words
- Calm: shown by white ground and one orange object (S-05, S-30). Weakened by V-21 and V-34.
- Fast: shown by S-05, S-29 and S-30. Weakened by V-28 and V-29.
- Trustworthy: shown by worded difference chips (S-20, S-21) and plain failure messages (S-31). Weakened by V-20, V-23 and V-24.

## Verdict
fix round needed. 0 BLOCKER, 7 MAJOR (V-20 to V-26), 13 MINOR (V-27 to V-39), 3 TASTE (V-40 to V-42). The direction is sound; the problems are roll-out finish. No client decision is needed to fix the majors.

## Not viewed
- Most `#state-*` variants beyond those logged (loading, offline, error and permission states of most screens).
- Arabic on the other 27 screens, and any Arabic at 768.
- Content below the first screenful on most long pages (S-06, S-09, S-12, S-17, S-19, S-22, S-27, S-29, S-33 and others at 360 and 768).
- Hover, focus, the opened Review bar, print preview of S-08.

## Viewed-states log
Base: http://localhost:8780/mockups/

| URL | state | width | observation |
|---|---|---|---|
| S-01.html#client | default | 360 | tidy card |
| S-01.html#client | default | 768 | centred, tidy |
| S-01.html#client | default | 1280 | centred, tidy |
| S-02.html#client | default dialog | 360 | white slab below backdrop |
| S-02.html#client | default dialog | 768 | white slab below backdrop |
| S-02.html#client | default dialog | 1280 | white slab below backdrop |
| S-03.html#client | default | 360 | fine |
| S-03.html#client | default | 768 | fine |
| S-03.html#client | default | 1280 | right side empty |
| S-04.html#client | default | 360 | readable |
| S-04.html#client | default | 768 | readable |
| S-04.html#client | default | 1280 | readable |
| S-05.html#client | default | 360 | big orange action |
| S-05.html#client | default | 768 | fine, plain rows |
| S-05.html#client | default | 1280 | narrow column, plain rows |
| S-06.html#client | default | 360 | one column, title wraps |
| S-06.html#client | default | 768 | sticky Save bar at Weight |
| S-06.html#client | default | 1280 | two zones, Save visible |
| S-07.html#client | default | 360 | ID label wraps |
| S-07.html#client | default | 768 | fine |
| S-07.html#client | default | 1280 | ID banner, clear actions |
| S-08.html#client | default | 360 | label fits |
| S-08.html#client | default | 768 | label fits |
| S-08.html#client | default | 1280 | split bilingual pairs, no brand |
| S-09.html#client | default | 360 | indented values |
| S-09.html#client | default | 768 | indented values, uneven grid |
| S-09.html#client | default | 1280 | indented values |
| S-10.html#client | default | 360 | clean results |
| S-10.html#client | default | 768 | clean results |
| S-10.html#client | default | 1280 | clean, narrow |
| S-11.html#client | default sheet | 360 | white slab |
| S-11.html#client | default sheet | 768 | white slab |
| S-11.html#client | default sheet | 1280 | white slab |
| S-12.html#client | default | 360 | count wraps |
| S-12.html#client | default | 768 | clean list |
| S-12.html#client | default | 1280 | two columns, repeated heading |
| S-13.html#client | default | 360 | row text wraps, tidy |
| S-13.html#client | default | 768 | tidy |
| S-13.html#client | default | 1280 | tidy, disabled confirm |
| S-14.html#client | default | 360 | nav three rows |
| S-14.html#client | default | 768 | nav orphan item |
| S-14.html#client | default | 1280 | flat problem list |
| S-15.html#client | default | 360 | rows wrap to two lines |
| S-15.html#client | default | 768 | stacked, tidy |
| S-15.html#client | default | 1280 | column tops offset |
| S-16.html#client | default | 360 | tall cards |
| S-16.html#client | default | 768 | tall, mostly empty cards |
| S-16.html#client | default | 1280 | full-width table, tidy |
| S-17.html#client | default | 360 | rows wrap unevenly |
| S-17.html#client | default | 768 | tidy |
| S-17.html#client | default | 1280 | tidy |
| S-18.html#client | default sheet | 360 | white slab |
| S-18.html#client | default sheet | 768 | white slab |
| S-18.html#client | default sheet | 1280 | white slab, sans ID |
| S-19.html#client | default | 360 | choices wrap |
| S-19.html#client | default | 768 | stacked alerts, tidy |
| S-19.html#client | default | 1280 | uneven alerts |
| S-20.html#client | default | 360 | cards, full-width fields |
| S-20.html#client | default | 768 | two-column cards |
| S-20.html#client | default | 1280 | strong ledger |
| S-21.html#client | default | 360 | summary and rows clear, green block says short |
| S-21.html#client | default | 768 | action visible |
| S-21.html#client | default | 1280 | action below fold |
| S-22.html#client | default | 360 | stacked card |
| S-22.html#client | default | 768 | tall cards |
| S-22.html#client | default | 1280 | clear table |
| S-23.html#client | default sheet | 360 | white slab |
| S-23.html#client | default sheet | 768 | white slab |
| S-23.html#client | default sheet | 1280 | white slab |
| S-24.html#client | default | 360 | headline in three lines |
| S-24.html#client | default | 768 | green missing block |
| S-24.html#client | default | 1280 | green missing block |
| S-25.html#client | default sheet | 360 | white slab |
| S-25.html#client | default sheet | 768 | white slab |
| S-25.html#client | default sheet | 1280 | white slab |
| S-26.html#client | default | 360 | fine |
| S-26.html#client | default | 768 | fine |
| S-26.html#client | default | 1280 | tidy form |
| S-27.html#client | default | 360 | strong list |
| S-27.html#client | default | 768 | centred column |
| S-27.html#client | default | 1280 | centred column |
| S-28.html#client | default | 360 | confirm below fold |
| S-28.html#client | default | 768 | list fills height |
| S-28.html#client | default | 1280 | centred column |
| S-29.html#client | default | 360 | indented values; "Other" at fold |
| S-29.html#client | default | 768 | cash overflows column |
| S-29.html#state-default | default (review view) | 1280 | cash overflows column |
| S-30.html#client | default | 360 | strong |
| S-30.html#client | default | 768 | strong |
| S-30.html#client | default | 1280 | strong |
| S-31.html#client | default | 360 | clear |
| S-31.html#client | default | 768 | clear |
| S-31.html#client | default | 1280 | clear |
| S-32.html#client | default | 360 | headline wraps to three lines |
| S-32.html#client | default | 768 | two lines |
| S-32.html#client | default | 1280 | two lines |
| S-33.html#client | default | 360 | clear, large count |
| S-33.html#client | default | 768 | clear |
| S-33.html#client | default | 1280 | clear |
| S-28.html#client | scrolled to bottom | 360 | disabled "Confirm received (0)" with explanation |
| S-06.html#state-error | error | 1280 | named fields, red borders, Save visible |
| S-06.html#state-offline | offline | 1280 | one alert with Try again, Save visible, Zone cut at fold |
| S-21.html#state-unsent | unsent | 1280 | no figures (V-24) |
| S-09.html#state-missing | missing | 1280 | green block (V-23); both statements shown |
| S-15.html#state-error-parcel | parcel error | 1280 | alert names the parcel; selection clear |
| S-14.html#state-empty | empty | 1280 | calm one-line success and one action |
| S-05.html#state-loading | loading | 1280 | quiet placeholders |
| S-01.html#state-locked | locked | 1280 | alert with wait time, disabled button |
| S-22.html#state-corrected | corrected | 1280 | V-38 |
| S-09.html#state-sms-failed | SMS failed | 1280 | red "Notification failed" chip; parcel details not shown in this state |
| S-21.html#state-returns-waiting | returns waiting | 1280 | alert and Confirm returns; clear |
| S-27.html#state-offline | offline | 360 | calm info alert, "Not sent" chips |
| S-27.html#state-revoked | revoked | 360 | alert and Sign in |
| S-27.html#state-confirmed | confirmed | 360 | success note above list |
| S-33.html#state-error | send failed | 360 | list gone (V-38) |
| S-29.html#state-non-cod | non-COD | 360 | "No cash to collect"; five choices fit |
| S-31.html#state-error | save failed | 360 | clear alert and short chip |
| S-09.html#state-return | return | 1280 | green "Recipient absent" block (V-23) |
| S-12.html#state-error | label error | 1280 | alert with Try again |
| S-21.html#state-save-failed | save failed | 1280 | alert, figures kept |
| S-16.html#state-stale | stale phone | 1280 | warning names the courier |
| S-07.html#state-error | label not printed | 1280 | alert with reprint |
| S-09.html#client | Arabic | 1280 | mirrored; value indent carries over |
| S-14.html#client | Arabic | 1280 | mirrored, tidy |
| S-21.html#state-default | Arabic | 1280 | mirrored, chips correct |
| S-27.html#client | Arabic | 360 | V-26, V-39 |
| S-29.html#state-default | Arabic | 360 | mirrored; indent carries over |
| S-32.html#state-default | Arabic | 360 | V-25 |
