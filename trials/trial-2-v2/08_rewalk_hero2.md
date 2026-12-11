# 08_rewalk_hero2.md - mode R (narrow), TRIAL 2, SIMULATED client
Owner: design-qa. Date: 2026-12-04. Scope: W-01..W-06 of 08_hero.md on S-06 and S-20 only. Pages served over HTTP (port 8780), styled. Widths were read back from the page. Values were set by script with an input event unless "real click" or "real typing" is stated. Language was switched with the page's button, clicked by script. Arabic is provisional.

## Verdicts
| ID | verdict | measurement |
|---|---|---|
| W-01 | verified | S-20 cards at 360 / 768 / 1024: hand-in box and Reason box equal the card content width (286 / 663 / 919 px). With "400.00", input scrollWidth/clientWidth 284/284, 661/661, 917/917 (a few 282, 659, 915, never over). Default measured on fresh load at all three widths; error, offline, save-failed, loading, unsent measured by hash. Unsent warnings use the full card (flag block 286 / 663 / 919 wide, 58 / 37 / 37 high). No document sideways scroll. 1280: still a table, default rows 82 / 82 / 82, hand-in 190, Reason 281; other states keep hand-in 190 |
| W-02 | verified | S-06 at 1280x800, Save bottom in document px: error EN 707, AR 759; save-failed EN 664, AR 731; offline EN 689, AR 753. All <= 800 (baseline 894, 951, 851, 909). Save is static, not sticky |
| W-03 | verified | #state-loading at 1280: two columns (seen), 0 of 13 listed inputs enabled, button "Saving..." disabled. #client: real click on empty Save gave the "Missing: ..." banner with focus on ow-d (origin). After filling by script, real click on Save showed "Saving..." with two columns (input lefts 77 and 612), then S-07 (404, not built). Save-failed and error states also two columns |
| W-04 | verified | #state-unsent total at 1280: initial "735.00 CUR provisional" and "25.00 CUR short provisional"; Hany 300.00: "35.00 CUR short provisional"; Hany 335.00: difference cell shows a dash, no chip there, Expected stays marked. Same at 360, footer scrollWidth/clientWidth 326/326, document 360/360, no child outside the row. Arabic total Expected carries the Arabic mark (at 335.00). Default: 0 visible provisional chips (768, 1024, 1280) |
| W-05 | verified | #client load: S-20 activeElement hi-o-d (1280, 1024, 768, 360; scrollY 0 read at 360). S-06 activeElement ow-d, neither origin radio checked (1280; ow-d unchecked and scrollY 0 at 360) |
| W-06 | verified | #state-unsent at 1280: EN ":" and "2" of "received: 2" both top 410; the line breaks before "received". AR "2" and the preceding word all top 443, on one line |

## New defects
| ID | severity | screen/state | width | what you saw | how to see it again |
|---|---|---|---|---|---|
| W-07 | MINOR | S-06 default, live validation | 1280 | After an empty Save, real typing "Test" in Sender name, Tab, and a real click on Walk-in: the banner still lists Sender name as missing, snd-d keeps aria-invalid=true and its red border, and "Choose where the parcel is from." stays under a selected Walk-in. In a script-filled run the marks cleared on the next Save. New in this log; 08_hero.md did not record whether errors clear, so regression or pre-existing is unknown | S-06.html#client, click Save, type in Sender name, Tab, click Walk-in |

Regressions count 1 = W-07 (counted as a new defect on a touched screen; origin unknown). Otherwise: no document sideways scroll at 360 (S-06 error, save-failed, offline, loading, hub, empty; S-20 default, error, offline, save-failed, loading, unsent, empty, no-parcels, permission-denied). Console: two 404 resource errors "from an earlier page load" (S-07 is not built; the other URL was not identified).

## Notes (not counted)
- S-20 at 360: in the office total the "provisional" chips wrap onto their own lines under each value. Readable, no overflow.
- S-06: in one zoomed screenshot after load at 1280 no focus ring was visible on Walk-in although it is the active element. Not measured further; worth a keyboard check.

## Not checked
S-30; S-06 at 768; full re-walk of flows; a native Arabic read. S-06 Arabic loading is not part of a verdict (Save bottom 659, read once).

## Viewed-states log
"seen" = screenshot looked at; "measured" = read by script only.
| URL (under /mockups/) | state | width | how | observation |
|---|---|---|---|---|
| S-20.html#client | default | 1280, 768 | seen | table at 1280; full-width fields in cards at 768, values readable |
| S-20.html | default | 1024, 360 | measured | fields equal card width; focus hi-o-d |
| S-20.html | error, offline, save-failed, loading | 360, 768, 1024, 1280 | measured | see W-01 |
| S-20.html#state-unsent | unsent | 360 | seen (total area) | chips on total; dash at 335.00 |
| S-20.html#state-unsent | unsent EN, AR | 1280 | seen | "received: 2" kept together; total marked |
| S-20.html | unsent | 768, 1024 | measured | warnings full card width |
| S-20.html | empty, no-parcels, permission-denied | 360 | measured | no sideways scroll |
| S-06.html#client | default, empty Save, filled, saving | 1280 | seen | two columns; banner; saving |
| S-06.html#client | after typing following empty Save | 1280 | seen | errors stay (W-07) |
| S-06.html#state-loading | loading | 1280 | seen | two columns, fields disabled |
| S-06.html#state-error | error EN, AR | 1280 | seen | two columns, Save in first screen |
| S-06.html#state-save-failed | save failed EN | 1280 | seen | two columns, Save in first screen |
| S-06.html | save failed AR, offline EN and AR | 1280 | measured | see W-02 |
| S-06.html | default, error, save-failed, offline, loading, hub, empty | 360 | measured | no sideways scroll |

owner claims: 6, verified: 6, not fixed: 0, cannot verify: 0, regressions: 1
