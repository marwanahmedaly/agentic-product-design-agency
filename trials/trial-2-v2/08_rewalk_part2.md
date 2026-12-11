# 08_rewalk_part2.md - Mode R re-walk, courier (TRIAL 2, SIMULATED client)

Owner: design-qa. Date: 2026-12-04. Width 360x740 unless stated. Own browser tab, closed after use; viewport reset.
Method: sign-in as sample courier omar from client.html, then taps on visible controls (by element reference; plain coordinate clicks were unreliable in the background tab). `bar` = state opened by URL. JavaScript was used to read text and sizes, and once to emulate the browser offline/online events (W-45).

## Verdicts
| ID | Verdict | What I did and saw |
|---|---|---|
| W-40 | verified | Without confirming handover: saved 412 (exact), 413, 415 (80, reason): list showed each, "3 done, 9 remaining", "Not confirmed: 9" and Confirm handover kept. Corrected 412 to Recipient absent: row changed. Confirmed handover, saved 417 Other: "4 done", earlier rows kept |
| W-41 | verified | 415, Delivered, Amount is different, type 80: "Expected: 150.00 CUR", "70.00 CUR short"; saved |
| W-42 | verified | 415, Recipient absent, Back: S-29 NE-070415. 415, Delivered, Amount is different, Back: S-30 NE-070415, 150.00 |
| W-43 | verified | Back tapped on S-33 (1 done) and S-32 (2 done, Arabic): same list. S-29 Back: href read only (carries the same list), not tapped |
| W-44 | verified | After 1 save, Not sent screen: "Not sent: 1", only 412. After 2 saves (413 non-COD), My cash: 100.00, only 412. Not reopened after the correction or the later saves |
| W-45 | not fixed | Partly changed: dispatching browser offline then online events on S-27 moved the list to offline (4 done, Not sent 4) and then success (13:45, Not sent 0), data kept. This was emulated by script, not a device. No visible product control found, and I found no non-bar trigger for session expiry (F-10 step 6; S-27.html lines 224-226 handle only offline/online) |
| W-46 | verified | Back 92x48, language 73x48, Sign out 91x48 at 360, 768, 1280; Arabic 81x48 and 123x48 at 360; --tap-min 48px on S-27 |
| W-47 | verified | Phones: 412 ...0112, 413 ...0113, 415 ...0115 (418 ...0142, 426 ...0126) |
| W-48 | verified | bar: S-29 error is NE-070426, Waleed Amin, 8 Mill St, no COD |
| W-49 | verified | 417 (COD 200), Other: "Nothing collected" shown; saved with note |
| W-57 | verified | bar/URL: S-27 sync-failed shows the "Sending failed..." banner; S-32 with sent=1 (hand-written URL) shows "Sent" chip; S-29 day-closed shows the day-closed note with no control in the state |
| C-28 | cannot verify | No text under 16 px and no target under 48x48 on S-27, S-28, S-29 error, S-31, S-32, S-33 (states measured). S-30 and S-29 default were not measured, so the whole claim is not proven. S-01 (body is not .courier) has 15 px labels and lede |
| V-20 | verified | S-29 418: 768 money 184-423 inside column 164-604; 1280 money 440-679 inside 420-860; single column; scrollWidth equals viewport |
| V-25 | verified | S-32 EN and AR: small label on one line, large amount below |
| V-26 | verified | S-27 AR: "Nile Express" and sign-out label each on one line. Header now takes two rows (100 px) |

## Courier flows
| Flow | Outcome | Note |
|---|---|---|
| F-07 | completed by clicks | Confirm handover, Tick all, Confirm received (12) |
| F-08 | completed by clicks | exact (412) and different amount (415) |
| F-09 | completed by clicks | Other (417) and Recipient absent (412, as correction) saved; Refused and Wrong address not tapped this run |
| F-10 | completed only via reviewer bar | session expiry; offline/online only by emulated events. Conflict link not tapped this run |
| F-11 | completed by clicks | 412 corrected; day-closed branch is bar only |
| F-12 | completed by clicks | My cash, Back |

## T3 (simulated, not a user test)
| Task | Budget | Actual | Result |
|---|---|---|---|
| T3 delivered COD, from the courier list after fresh sign-in | 4 taps | 3 (row NE-070412, Delivered, Collected exactly 100.00) | pass; list marks 412 |

## New defects
| ID | Severity | Screen, width | Saw / how to see | Owner |
|---|---|---|---|---|
| W-90 | MINOR | S-30, 360 | Top-bar Sign out links to `S-01.html#client`; S-27, S-29, S-31, S-32, S-33 link to `#state-success`. So no "signed out" message is expected from S-30 (href read, not tapped) | ui-designer |
| W-91 | MINOR | S-29 and S-33, 360 | Same outcome (412) is "12:20" on S-29 and "11:58" on S-33, which also says "Recorded offline" although it was saved from the online list (09:02) | ui-designer |
| W-92 | MINOR | S-27 after S-28, 360 | With outcomes already recorded, Confirm received returns to the list with marks removed but no confirmation message | ui-designer |
| W-93 | MINOR | S-27 success, 360 | After emulated offline/online, a conflict for NE-070426 appears although nothing was recorded for it in this run | ui-designer; ux-designer |

## Viewed-states log
| URL / state | How | Width | Observation |
|---|---|---|---|
| client.html | URL | 360 | sample users |
| S-01 default | click; also bar | 360 | sign-in works; 15 px labels |
| S-27 default | click | 360 | 12 not confirmed |
| S-27 recorded | click | 360 EN, AR | see W-40, V-26 |
| S-27 offline, success | emulated events | 360 | text read, no screenshot |
| S-27 sync-failed | bar | 360 | failure banner |
| S-28 default | click | 360 | 12 ticked, Confirm received (12) |
| S-29 default | click | 360; 768 and 1280 by URL | 412, 415, 417 by click; 418 by URL |
| S-29 non-cod, success, correcting | click | 360 | 413 non-cod; 412 success and correcting (read as links/text) |
| S-29 error, day-closed | bar | 360 | text read |
| S-30 default, non-cod, absent (and correction), other | click | 360 | as above |
| S-31 default | click | 360 | 70.00 short |
| S-32 default | click; sent variant by URL | 360 EN, AR | 100.00 |
| S-33 default | click | 360 | Not sent: 1 |

Other courier states were not reopened in this re-walk. Arabic wording is provisional (no native speaker review).

## Summary
Owner claims: 15, verified: 13, not fixed: 1, cannot verify: 1, not tested: 0, regressions or new defects: 4 minor (not proven to be regressions).
