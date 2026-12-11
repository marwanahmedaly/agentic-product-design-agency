# 08_qa_part2.md - Mode A walkthrough, PART 2: courier (TRIAL 2, SIMULATED client)

Owner: design-qa. Date: 2026-12-04. Scope: F-07 to F-12 and the courier side of F-19 and F-20, courier screens S-27 to S-33 plus S-01. Served from http://localhost:8780/mockups/ with `#client` (reviewer bar hidden). Task test is simulated, not a user test.

Verdict: **FAIL** (blocker 0, major 8, minor 12).

## Method and limits
- Entry: sign in at S-01 as the sample courier `omar` from client.html. Flows were walked by taps on visible controls at 360x740.
- Direct URLs were used to re-open a screen for branch testing and to view condition-only states. Condition-only states opened this way are marked `bar` in the log.
- The prototype is static: state travels in the URL hash. "List survives closing the browser" (F-10 step 3) is **not demonstrable**; a real browser close was not tested.
- Wide-width check is limited to default states (see log). The other states were not viewed at wide width.
- The pane changed width during the wide pass and cleared the 1280 emulation several times; actual widths are stated per row.
- `javascript_tool` was used only to inspect (state, text, scrollWidth, target sizes, hrefs), to scroll an element into view and to reload.

## Flows
Flows: completed by clicks 7 of 8; via reviewer bar only 1; not completable 0.

| Flow | Rating | Notes |
|---|---|---|
| F-07 morning handover | completed by clicks | S-27, Confirm handover, S-28, Tick all, Confirm received (12), S-27 confirmed. 3 taps. Button count follows ticks (0, 1, 12). See W-56 |
| F-08 delivered, COD | completed by clicks | 3 taps (row, Delivered, Collected exactly). Different-amount branch can be clicked through but shows the wrong expected amount (W-41). Result list wrong for other parcels (W-40) |
| F-09 absent, refused, wrong address, other | completed by clicks | All four choices open S-30. Absent and Other were reached by taps from the row; Refused and Wrong address were tapped after reopening S-29 by URL. Save tapped for Absent (as a correction) and Other. Empty Other note is refused. Result list wrong (W-40) |
| F-10 offline and auto sync | completed only via reviewer bar | Steps 1, 3 and 5 can be clicked. Going offline (step 2), automatic sending (step 4) and session expiry (step 6) have no product control or transition (W-45). Conflict link on S-27 success does open S-33 |
| F-11 correct an outcome | completed by clicks | Row, Correct outcome, Recipient absent, Save correction (4 taps). The list afterwards still says Delivered (W-40). Closed-day failure branch has no state (W-57) |
| F-12 cash to hand in | completed by clicks | My cash, then Back. Figures and Back target wrong (W-43, W-44) |
| F-19 courier side | completed by clicks | Wrong password gives the error and keeps the username; 5 wrong tries give the lock; correct sign-in lands on S-27; Sign out is 1 tap to S-01 "signed out". Idle warning applies to office screens only. First sign-in with no connection and session expired: bar. See W-53 |
| F-20 switch language | completed by clicks | 1 tap; same screen, RTL, Arabic marked provisional. Typed note on S-30 and the tick on S-28 were kept. Switched back to English with the same control. See W-50 |

## Task test (simulated)
| Task | Budget | Actual | Result | Note |
|---|---|---|---|---|
| T3 delivered COD expected amount, from the courier list (fresh sign-in) | 4 taps | 3 taps (row NE-070418, Delivered, "Collected exactly 250.00 CUR, save"); 3 screen changes, back on S-27 | pass | Amount is shown on S-29 and S-30 before the last tap; no typing. Row was visible without scrolling. The list result is only correct for NE-070418: for other parcels it marks NE-070418 instead (W-40). Time not measured |

## Offline and sync states
- Seen: offline banner in words on S-27, S-28, S-29, S-30, S-31, S-32, S-33; "Not sent" marks and counts; S-33 sending, failed (data safe, will retry), all sent; conflict message for NE-070426 on S-27 success and S-33 error; S-01 "outcomes not yet sent are kept"; revoked and expired on S-27.
- No "try sending" button on S-33, consistent with 04_screens.md.
- Not demonstrable: automatic sending, persistence on the phone.

## Touch targets and layout
- No horizontal scroll at 360 in the states audited (scrollWidth 360 = clientWidth 360), in English and in the Arabic screens measured.
- Parcel rows, tick rows (visibly about 65 px) and outcome buttons (Other measured 320x56) meet 48 px. The only targets measured under 48 on S-27 to S-33 are the top-bar controls, all 44 px high (W-46). S-01: none under 48.

## Defects
| ID | Severity | Screen / state, width | What I saw | How to see it again | Owner |
|---|---|---|---|---|---|
| W-40 | MAJOR | S-27 recorded, 360 | After a save the list shows only NE-070418 as "Delivered / Not sent", "1 done". Seen after saving NE-070413 delivered (413 stays unmarked), NE-070415 Other, a different-amount save, and a correction of 418 to Recipient absent (still "Delivered"). In a fresh run, recording without confirming handover also removes all "Not confirmed" marks and the Confirm handover button | S-27, tap NE-070413, Delivered, Save | ui-designer |
| W-41 | MAJOR | S-31 default, 360 | Expected amount is 250.00 CUR for another parcel. From NE-070412 (100.00), "Amount is different" opens S-31 without id or amount; typing 80 shows "170.00 CUR short" | S-27, NE-070412, Delivered, Amount is different, type 80 | ui-designer |
| W-42 | MAJOR | S-30 and S-31 Back, 360 | Back drops the parcel. Tapping Back on S-30 for NE-070415 lands on S-29 for NE-070418 (Mona Adel, 250.00), with live outcome buttons. A courier could record on the wrong parcel. S-31 Back link is `S-30.html#client` (default 418; href read, not tapped) | S-27, NE-070415, Recipient absent, Back | ui-designer |
| W-43 | MAJOR | S-29, S-32, S-33 Back, 360 | Back goes to a fixed list snapshot, not the list the courier came from. S-33 Back tapped: coming from a list with 1 done (09:02, online) it lands on offline, 10 done, 11:00. S-32 Back href is the same fixed `S-27.html#state-offline` (href read; tapped only after coming from the offline list). S-29 recorded-parcel Back href is `S-27.html#state-confirmed`, a list with no outcomes (href read, en and ar; not tapped) | S-27 recorded, tap "Not sent: 1", Back | ui-designer |
| W-44 | MAJOR | S-32 and S-33 default, 360 | Figures contradict the list. With one outcome (250.00), "My cash" shows 425.00 CUR from three deliveries; "Not sent: 1" opens a screen saying "Not sent: 10" with ten rows | F-08 on NE-070418, then My cash; or tap "Not sent: 1" | ui-designer |
| W-45 | MAJOR | S-27, S-32, S-33, S-01 | Offline entry, automatic send/success and session expiry are reachable only from the review bar (the offline list is also reached by accident through W-43). 04_screens.md declares these condition-only, but also says no flow step depends on them, while F-10 steps 2, 4 and 6 do. Lead may accept as a static-prototype limit; otherwise add a simulated transition | Walk F-10 from S-27 | ui-designer; ux-designer for the contradiction |
| W-46 | MAJOR | Top bar, S-27 to S-33, 360 and 1280 | Back 92x44, العربية 73x44, English 81x44 (79x44 on S-27), Sign out 91x44, تسجيل الخروج 123x44. R-032 requires at least 48x48. mockup.css `--tap-min` is 44px (components.md also says 44) | Measure `.tb` controls on any courier screen | ui-designer |
| W-47 | MAJOR | S-29 default and non-cod, 360 | Different parcels show the same phone, +99 1 555 0142 (Mona Adel's): seen on NE-070412, 070413, 070415 | Open those rows | ui-designer |
| W-48 | MINOR | S-29 error, 360 (bar) | Titled NE-070426 but shows Mona Adel, her address and 250.00 CUR; on the list 070426 is Waleed Amin, 8 Mill St, no COD | S-29.html#state-error | ui-designer |
| W-49 | MINOR | S-30 other, 360 | COD parcel with "Other" shows no "Nothing collected". F-09 step 2 says COD parcels show 0 collected; the 05_content.md note for confirm.zeroCollected lists only absent, refused, wrong address | NE-070415, Other | ux-designer, then content-designer / ui-designer |
| W-50 | MINOR | S-27 Arabic, 360 | Top bar wraps: "Nile Express" and "تسجيل الخروج" each break onto two lines | S-27, tap العربية | ui-designer |
| W-51 | MINOR | S-33 loading, 360 (bar) | Spinner renders as a narrow grey bar (measured 6x28, display inline) touching "Sending. Left: 6" | S-33.html#state-loading | ui-designer |
| W-52 | MINOR | S-27 console | Repeated `TypeError: Cannot read properties of null (reading 'textContent')` at S-27.html:170. Cause inferred: skeleton rows in the loading state have no `b`. No visible effect observed | Load S-27, read console | ui-designer |
| W-53 | MINOR | S-01 then browser Back, 360 | After Sign out, browser Back shows S-29 with recipient, address, phone and amount. F-19 step 4 says Back shows nothing. Static-prototype limit unless simulated | S-29, Sign out, browser Back | ui-designer |
| W-54 | MINOR | S-30 other-error, 360 | After typing a note, the "Add a short note" error and red border stay until Save | Other, Save empty, type a note | ui-designer |
| W-55 | MINOR | S-27 vs S-28, 360 | Different order: S-27 lists 070411, 070413, 070418, 070412; S-28 lists by ID. Harder to tick against the list | Compare both | ux-designer |
| W-56 | MINOR | S-27 confirmed, 360 | Says "Parcels you left unticked were reported" even after all 12 were ticked. Only the tick-all path was clicked; that a partial confirm shows the same list is inferred from the fixed target `S-27.html#state-confirmed` | F-07 with Tick all | ui-designer |
| W-57 | MINOR | S-27, S-29, S-32 | Coverage gaps: `cour.banner.sync` (F-10 step 4 failure banner) not in S-27; no sent example on S-32 (`myCash.sent` not found in the mockup); no "day already closed" state on S-29 (F-11 failure; 04_screens lists only reassigned) | search mockups; compare 04_flows.md | ui-designer; ux-designer |
| W-58 | MINOR | S-27, 1280 | "Zone 2" splits across lines in NE-070418's address ("Zone / 2") because the COD amount sits beside it | S-27 at 1280 | ui-designer |
| W-59 | MINOR | S-29, 360 and wide, en and ar | Values are indented about 40 px from their labels (looks like unreset `dd` margin, inferred) | Open any parcel | ui-designer (visual-critic may overrule) |

## Viewed-states log
`click` = reached with product controls. `bar` = opened by its state URL (the bar itself is hidden under `#client`); each such target is the same `#state-` link the reviewer bar offers (the links for these states were found in the bar markup of the eight files by search). Every row was opened; observations are from screenshot and/or page text.

| URL (state) | How | Width | Observation |
|---|---|---|---|
| S-01 default | click | 360 | styled; username, password, language |
| S-01 error | click | 360 | wrong-password message, username kept |
| S-01 locked | click (5 tries) and bar | 360 | 15 min wait, button disabled |
| S-01 success | click (Sign out) | 360 | "signed out" message |
| S-01 loading | bar | 360 | fields and button disabled |
| S-01 session-ended | bar | 360 | warning text |
| S-01 courier | bar | 360 | unsent outcomes kept |
| S-01 offline | bar | 360 | sign-in needs connection |
| S-27 default | click | 360 | 12 not confirmed, Confirm handover |
| S-27 confirmed | click | 360 | marks gone, success message |
| S-27 recorded | click | 360, en and ar | 1 done, Not sent: 1 (W-40) |
| S-27 offline | click (via Back, W-43) | 360, en and ar | banner, 10 done, 10 not sent |
| S-27 success | bar | 360 | 13:45, 0 not sent, conflict for 070426 |
| S-27 loading | bar | 360 | skeleton rows, My cash active |
| S-27 empty | bar | 360 | nothing assigned, 08:30 |
| S-27 error | bar | 360 | needs connection, Try again |
| S-27 revoked | bar | 360 | signed out by manager |
| S-27 expired | bar | 360 | session expired |
| S-28 default | click | 360, en and ar | 12 ticks, count on button |
| S-28 offline | bar | 360 | saved here, sent later |
| S-28 error | bar | 360 | not saved |
| S-28 loading | bar | 360 | saving, disabled |
| S-28 empty | bar | 360 | nothing to confirm, Back |
| S-28 success | bar | 360 | confirmed, Back |
| S-29 default | click | 360 | 418, 412, 415 (W-47, W-59) |
| S-29 non-cod | click | 360 | "No cash to collect" (413) |
| S-29 success | click | 360, en and ar | outcome 12:20, Not sent, Correct outcome |
| S-29 correcting | click | 360 | five outcome buttons |
| S-29 offline | bar | 360 | banner, buttons live |
| S-29 error | bar | 360 | reassigned, no outcome buttons (W-48) |
| S-30 default | click | 360 | 250.00 and 100.00 shown before save |
| S-30 non-cod | click | 360 | no cash, Save |
| S-30 absent (also refused, wrong address, correction variant) | click (some after reopening S-29 by URL) | 360 | "Nothing collected" |
| S-30 other | click | 360 | note field |
| S-30 other-error | click | 360, en and ar | note required (W-54) |
| S-30 loading | bar | 360 | Saving, disabled |
| S-30 error | bar | 360 | not saved |
| S-30 offline | bar | 360 | banner |
| S-30 correction | bar | 360 | Correction chip, Save correction |
| S-31 default | click | 360; ar by URL | inline errors; "170.00 CUR short"; decimal keypad |
| S-31 empty | bar | 360 | amount error |
| S-31 error | bar | 360 | not saved, 50.00 short |
| S-31 loading | bar | 360 | disabled |
| S-31 offline | bar | 360 | banner |
| S-32 default | click | 360, en and ar | 425.00, three "not sent" (W-44) |
| S-32 offline | bar | 360 | banner |
| S-32 empty | bar | 360 | 0.00 CUR |
| S-32 error | bar | 360 | no list yet |
| S-33 default | click | 360; ar by URL | Not sent: 10 |
| S-33 offline | bar | 360 | sends when online |
| S-33 loading | bar | 360 | W-51 |
| S-33 error | click (conflict link on S-27 success, itself opened by URL) | 360 | conflict message; failed, data safe |
| S-33 success | bar | 360 | all sent |
| S-33 empty | bar | 360 | all sent |
| S-27 default | URL | 1280 | centred 440 px column; W-58 |
| S-28, S-31, S-33 default | URL | pane width after 1280 was cleared (about 1300, not read per screen) | centred column, no clipping in the visible part |
| S-30 default | URL | 1301 (measured) | centred column, no horizontal scroll |
| S-32 default | URL | pane width (not read) | centred column, no clipping seen |
| S-29 default, S-01 default, S-27 offline | URL | 1280 | **partial view only** (cropped capture); S-29 scrollWidth = 1280; layout not fully judged at wide width |

States viewed at 360: 54 of 54 `state-` sections on S-01 and S-27 to S-33.

## Not checked
- Non-default states at wide width.
- Real offline behaviour, storage across browser close, timing, one-handed use on a device, screen reader.
- Arabic wording (provisional, no native speaker review). RTL layout was spot-checked on S-27 to S-33.

## Housekeeping
The Browser pane was at its tab cap, so I closed one pre-existing `file://` tab (tab-27, S-27) to open my own tab (tab-45). My tab is closed and its viewport was reset. Temporary localStorage keys used for the audit script were removed.
