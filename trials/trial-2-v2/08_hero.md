# 08_hero.md - mode A walkthrough of the 3 hero screens, TRIAL 2, SIMULATED client
Owner: design-qa. Date: 2026-12-04. S-06 (clerk register, desktop), S-20 (manager cash, desktop), S-30 (courier outcome, phone 360). Flows run in the #client view with visible controls only. Task counts are simulated, not user testing. Arabic is provisional. Pages were styled and served over HTTP (port 8780, already running from another chat). The pane changed width several times and cleared my emulated size; widths below are the ones read back at the time.

## Hero flows
| flow | result | detail |
|---|---|---|
| S-06 register walk-in (F-01 steps 3-4) | completed by clicks | Walk-in, fields typed with Tab, Zone 1, weight, COD Yes, amount 180, price "35.00 CUR", Save and print label showed "Saving..." then went to S-07 (404, not built). Flow ends there. Entry from S-05 not built. Empty Save gave the "Missing: ..." banner plus "Choose where the parcel is from." with focus on origin. Done at about 1244x897 (pane width). |
| S-20 reconcile (F-13 steps 2-4) | completed by clicks (1280) | Emptied Hany's hand-in, close: "Enter the amount handed in by Hany Reda, even if it is zero." Retyped: figures returned. Emptied Omar's reason, close: "Add a reason for the difference for Omar Saleh." Typed it, close went to S-21 (404, not built). At 1080px and below the typed amounts cannot be read (W-01). |
| S-30 delivered COD (F-08 step 3) | completed by clicks (360) | "Collected exactly 250.00 CUR, save" went to S-27 (404, not built). "Amount is different" goes to S-31 (404, not built). |
| Other segments on hero screens: hub registration on S-06 (F-04 steps 4-5), other outcomes on S-30 (F-09 step 3), correction on S-30 (F-11 step 3) | only via reviewer bar | Their entry screens (S-12, S-29) are not built, so this is not logged as a defect. States viewed by hash; saves not completed. |

Main hero flows: completed by clicks 3 of 3 (each only for the built segment). Other segments: via bar only 3. Not completable 0.

Language: English to Arabic and back, using the header control, on S-06 (360), S-20 (360, 1280), S-30 (360, 1280). Direction flipped, provisional notice shown, English text restored identically.

## Task tests (00_strategy.md)
| task | budget | actual | pass/fail |
|---|---|---|---|
| T2 register walk-in and print | 6 interactions plus typing | Observed on S-06: Walk-in, Zone, COD Yes, Save = 4. Assumed: +1 "Register a parcel" on S-05 (not built) = 5 up to Save; +1 Print in browser dialog (A-57; not built) = 6 | pass up to Save; end to end not testable (S-05, S-07, print) |
| T3 courier delivered COD, expected amount | 4 taps | Observed on S-30: 1 tap. Assumed from F-08: parcel row (S-27) 1 and "Delivered" (S-29) 1; total 3. Amount 250.00 CUR shown before the tap; primary button 320x75px at 360, in first screen | pass for the built tap; other 2 taps not testable |
| T5 close the day from cash screen | 5 beyond typing hand-ins | Observed: reason field 1 (reachable by Tab as well), "Check and close the day" 1, reaching S-21. Added 1 to focus the first hand-in field (no autofocus on load, W-05; sample is pre-filled). Total 3. Assumed: "Close day and lock" +1 = 4. Each unresolved parcel on S-21 would add 1 | pass up to S-21; S-21 not built |

## Defects
| ID | severity | screen/state | width | what you saw | how to see it again |
|---|---|---|---|---|---|
| W-01 | MAJOR | S-20 default, unsent, error, offline, save-failed, loading (cross-ref V-01) | 360, 768, 1024 (card mode, 1080 and below) | Hand-in field about 80-85px: the typed amount is invisible (only "CUR"). Reason clipped to a few letters. Unsent at 360: Hany's warnings squeezed into a very narrow column. Money the manager types cannot be checked. Cause: `.ledger .col-*` widths still apply in card mode (specificity). | Open S-20.html at 768; look at Omar Saleh "Handed in" |
| W-02 | MINOR | S-06 error, save-failed, offline | 1280x800 | Save bottom y=894 (Arabic error 951), 851, 909: below the first screen once a banner is shown (V-02 target about 650) | S-06.html#state-error at 1280x800 |
| W-03 | MINOR | S-06 loading | 1280 | Form drops to one narrow column with an empty right side; Save bottom y=1327. The live saving step after clicking Save keeps two columns, so the two disagree | S-06.html#state-loading |
| W-04 | MINOR | S-20 unsent | 1280 | inferred (R-042, S-20 layout): office total includes Hany's provisional expected but carries no provisional mark. With Hany typed as 300.00 the total reads expected 735.00 and "35.00 CUR short" as if final | S-20.html#state-unsent; type 300.00 for Hany |
| W-05 | MINOR | S-20 default (also S-06 default) | 1280 | No field has focus on arrival (activeElement is body), against 04_flows A-55; on S-20 costs one extra interaction. On S-06 no extra cost since Walk-in is tapped first | load S-20.html#client and type |
| W-06 | MINOR | S-20 unsent | 1280 (table mode) | The number in "Outcomes not yet received: 2" wraps alone onto a second line under Hany's name | S-20.html#state-unsent at 1280 |

Not defects: dead links to unbuilt screens (S-07, S-21, S-27, S-31 followed and returned 404). S-30 correction pill uses the interim key parcel.history.correction (comment in S-30.html); a proper key is a content decision.

## Not tested
Hub-mode save and counter, "Try again", lookup submit, "Back to batch", Back and Sign out targets (unbuilt), print dialog. Phone and COD-amount errors on S-06 were seen in the bar error state, not produced by clicking. Copy was not systematically compared key by key with 05_content.md (only strings seen on screen against the S-06, S-20, S-30 sections, by eye; Arabic not compared).

## Viewed-states log
States viewed: 25 of 25 (S-06 7, S-20 9, S-30 9). Access: "click" = reached by controls or direct page load in client view; "bar" = reached by state hash. Long pages were seen as the visible screen unless noted.

| URL (under /mockups/) | state | width | access | observation |
|---|---|---|---|---|
| S-06.html#client | default | 1280 | click | two columns, price hint and Save in right column; English |
| S-06.html | default Arabic | 1280, 768 | click/bar | mirrored, notice under header; 768 sticky Save bar, clear of fields at end of form |
| S-06.html#client | default English and Arabic | 360 | click | header two rows, no sideways scroll; search icon opens field |
| S-06.html#client | live validation | about 935 | click | missing-fields banner, red fields, sticky Save |
| S-06.html#client | filled, then saving | about 1244 | click | selections ticked, price 35.00 CUR, "Saving..." on button |
| S-06.html#state-empty | empty (draft kept) | 1280, 360 | bar | "Draft kept: 4 fields filled." |
| S-06.html#state-loading | loading | 1280, 360 | bar | fields disabled; one column at 1280 (W-03) |
| S-06.html#state-error | error | 1280 (Arabic shot, English measured), 768, 360 | bar | banner and per-field messages |
| S-06.html#state-save-failed | save failed | 1280, 360 | bar | "Not saved. Nothing was lost. Try again." |
| S-06.html#state-offline | offline | 1280, 768 (Arabic), 360 | bar | banner with Try again; "Needs a connection" by Save |
| S-06.html#state-hub | hub | 1280 (English, Arabic), 360 | bar | "Hub batch, parcel 19 of 20", Hub preselected, Back to batch |
| S-20.html | default | 1280 English and Arabic | click | table, 82px rows, values visible |
| S-20.html | default | 1024 (lower part), 768, 360 (English, Arabic) | click | cards; fields collapsed, amount invisible (W-01) |
| S-20.html#client | live errors (blank row, missing reason) | 1280 | click | named banner each time; S-21 404 when complete |
| S-20.html#state-empty | no cash | 1280, 360 | bar | message and close button |
| S-20.html#state-empty-noparcels | no parcels | 1280, 360 | bar | message only; nav gives the way on |
| S-20.html#state-loading | loading | 1280, 360 | bar | skeletons, button disabled |
| S-20.html#state-error | closing refused | 1280, 360 | bar | two banners; 360 fields collapsed |
| S-20.html#state-save-failed | save failed | 1280, 360 | bar | "Not saved. Your figures are kept." |
| S-20.html#state-offline | offline | 1280 (top), 360 (table part) | bar | strip "No connection. What you typed is kept.", mark by button at 1280 |
| S-20.html#state-unsent | unsent | 1280, 360 | bar | Hany provisional with dash; flagged 60.00 CUR; typed 300.00 gives "10.00 CUR short"; "2" wraps; 360 squeezed |
| S-20.html#state-permission-denied | clerk refused | 1280, 360 | bar | "Go to my home" |
| S-30.html | default | 1280 (English, Arabic), 360 (English, Arabic) | click | amount largest text, one primary, notice under bar in Arabic |
| S-30.html#state-loading | loading | 1280, 360 | bar | "Saving..." disabled |
| S-30.html#state-error | error | 1280, 360 | bar | "Could not save on this phone..." |
| S-30.html#state-offline | offline | 1280, 360 | bar | offline note, save still offered |
| S-30.html#state-absent | absent COD | 1280, 360 | bar | "Nothing collected", Save |
| S-30.html#state-non-cod | no cash | 1280, 360 | bar | "No cash to collect on this parcel." |
| S-30.html#state-other | other | 1280, 360 | bar | note field; Save with empty note (script click) shows the note error with focus in field |
| S-30.html#state-other-error | other, note missing | 1280, 360 | bar | red field and message |
| S-30.html#state-correction | correction | 1280, 360 | bar | "Correction" pill, "Save correction" |

At 360, bar access by hash sometimes scrolled the S-30 top bar out of view; this is anchor behaviour of the review links, not logged as a defect.

## Verdict
**fail** (blocker 0, major 1, minor 5).
