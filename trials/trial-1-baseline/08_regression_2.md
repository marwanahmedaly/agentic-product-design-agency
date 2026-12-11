# Regression round 2, part 2 of 2: courier phone screens S-15..S-20 (S-16 and S-18 Arabic RTL), S-01 at phone width

Mode A. Built-in browser pane, tabId `seed`, http://localhost:8780/mockups/ (HTTP; styled: green app bar, cards, chips, inverse offline strip all rendered). Viewport 360x740; `innerWidth` re-read = 360 after every navigation and inside every state script (it never reset this time). Not done: 1280px (brief scoped this part to 360), no PNG files saved, no `evidence/` claimed. 24 screenshots looked at (all 360 wide). `04_flows.md` and my earlier report were read; `04_screens.md` and `05_content.md` were NOT read, so I make no claim on copy-vs-05_content.

Method honesty: state-toolbar links were opened with DOM `.click()` in a script (hash change, equal to tapping) to read every state's text, and `location.hash` was set directly for some screenshots. REAL clicks (pointer on screen): S-17 Delivered, "Use the expected amount", Save outcome (-> S-15); S-01 mock-bar "courier Omar Saleh" link; S-15 "Confirm parcels received" banner; S-20 tick row; S-20 "Confirm received". Link targets of every control were read from the DOM `href`.

States opened (all 360, scrollWidth read in each): S-15 8, S-16 7, S-17 14, S-18 14, S-19 8, S-20 9, S-01 8 = 68 states. Seen in a screenshot: S-15 default, offline (top and done rows), confirm banner; S-16 default, offline (top and done rows); S-17 default, delivered, filled, offline, done (correction); S-18 default, difference, delivered; S-19 default, conflict, offline; S-20 default, error, offline; S-01 default. All other states were read as text only.

## (a) Earlier defects (08_walkthrough_3_courier.md)

| ID | Earlier sev | Status | Evidence (round 2) |
|---|---|---|---|
| W-100 | MAJOR | fixed | S-15 offline and default: chips now stacked on their own lines under the address; ids, names, addresses unbroken on every row (screenshots of Tarek/Mariam/Hanan/Sherif/Dina/Youssef/Nadia rows). Row 336 x 149 px. |
| W-101 | MAJOR | fixed | S-16 offline screenshots: Arabic names and addresses whole, ids on one line, row 336 x 149 (was about 330 tall). |
| W-102 | MAJOR | fixed | S-01 has no `<form>`; no `?` in any URL after any click or any state (`location.search` empty in all 68 states). Sign in is a plain link. |
| W-103 | MAJOR | partly | The mock bar now has three role links; the courier one goes to `S-15.html#state-confirm` (real click works). But the product "Sign in" button is still hard-wired to `S-02.html` for every role; the English/Arabic toggle on S-01 is inert (both link to `#state-default`), so an Arabic courier cannot reach S-16 from S-01. |
| W-104 | MAJOR | fixed | S-17: Save with nothing chosen -> error "Choose one outcome first"; Delivered -> amount field (empty) -> "Use the expected amount" fills 50 (real clicks) -> Save -> `S-15.html#state-success` ("Saved on this phone. 2 waiting to send"). No query string. See W-302 for the caveat. |
| W-105 | MAJOR | fixed | S-20 opens "0 of 8 received", all unticked; no form, no query. Confirm with nothing ticked -> warning "Nothing is ticked..." (real click). 7 of 8 and 8 of 8 states lead to success pages and S-15 "You confirmed 8 of 8". New problem with the tap chain: W-301. |
| W-106 | MAJOR | not fixed (Q-21 open) | Arabic path still leaves Arabic; exact points in section (c). Now documented in the S-16 toolbar ("S-19 and S-20 are English only (Q-21)"). |
| W-107 | MAJOR | fixed | Sample data now agree, see section (c). Omar: S-15 default 3 out for delivery + "Done today (5)" (3 delivered, absent, refused) = S-11 "8 parcels, delivered 3, out for delivery 3, not delivered 2". S-19 default 650 / 5 saved / 0 waiting; S-19 offline 700 / 7 / 2 waiting = S-15 offline "Done today (7)", "2 waiting", and S-13 expected 700 (handed in 650, short 50; Hanan 350, Sherif 300, Tarek 50). |
| W-108 | MINOR | not fixed | Offline strip (inverse bar) on S-15, S-16, S-17, S-19, S-20: the dot still sits alone on its own line above the text (seen in screenshots on S-15 offline, S-16 offline, S-17 offline, S-19 offline, S-20 offline). |
| W-109 | MINOR | fixed | S-15 error state strip now shows "0 waiting to send" and the "Cash and sync" link. |
| W-110 | MINOR | fixed | S-17/S-18: default shows only outcome buttons + Save; amount field appears only after Delivered (empty, "Expected: 50 EGP" at 18 px); Absent/Refused/Wrong address show "Note (optional)" and no amount. On S-17 default, card + 4 buttons + Save all fit in one 740 px screen (once the mock bar is scrolled past). |
| W-111 | MINOR | not fixed | S-19 error state: strip says "Offline" yet "Send now" is enabled and links to success; S-19 offline state disables it with a reason. Same rule, two behaviours. |
| W-112 | MINOR | fixed | S-20 loading and error now show "8 of 8 received" with 8 rows (error) and consistent counts; the S-15 "Confirm parcels received" banner appears only in the T1 state (`#state-confirm`), where the 8 parcels read "Assigned". |
| W-113 | MINOR | fixed | S-18 amounts now read "ج.م" ("الدفع عند التسليم: ج.م 50", label "(ج.م)"). Ids stay Latin (expected). New English leak: W-300. |
| W-114 | MINOR | fixed | S-15/S-16: phone number "0000 000 0000" now shown beside the Call button on each out-for-delivery row (Arabic: number left of the button). Done rows have no call (acceptable). `tel:00000000000` is a fake number. |
| W-115 | MINOR | not fixed | Mock bar still pushes content down: S-17 bar about 523 px of 740 (14 links), S-18 about 480, S-15 about 320, S-19 about 185. Mock-only; warn the client at demo. |

Totals: 16 retested; fixed 11, partly 1, not fixed 4, cannot re-test 0.

## (b) New defects

| ID | Sev | Screen/state | Width | What I saw |
|---|---|---|---|---|
| W-300 | MINOR | S-18 `#state-delivered`, `#state-filled`, `#state-error-amount` (Arabic) | 360 | English sentence "Fields marked * are required." (`lang=en`, left-aligned) on an Arabic RTL page, between the outcome buttons and the amount field (screenshot looked at). Also an English "required" string in the amount label (visually hidden). |
| W-301 | MAJOR | S-20 default (tap path) | 360 | The count is static ("0 of 8 received") after ticking (I ticked one row by real click: checkbox checked, count unchanged). "Confirm received" in default and zero states links to `#state-zero`; zero links to itself. So a tester who ticks all 8 and taps Confirm stays on the "Nothing is ticked" warning forever; the success page is reachable only from the mock bar. S-17 works by taps; S-20 does not. F-03 step 2 cannot be clicked end to end without the toolbar. |
| W-302 | MINOR | S-17 `#state-filled` Save -> S-15 `#state-success` | 360 | The courier was online on S-17, but Save lands on the S-15 success view that has the offline strip and "2 waiting to send" (the T2b view). `S-17#state-success` ("Outcome saved. My parcels") is reachable only via the mock bar. Also "Use the expected amount" in `#state-filled` links on to `#state-difference` (amount 40), a mock chain, not product behaviour. |
| W-303 | MINOR | S-19 `#state-error-conflict` | 360 | Omar's cash screen shows "Parcel NE-204894 clashed with another record" which is Ahmed Nabil's parcel/phone (04_flows: conflict on Ahmed's record). Only the mock-bar caption says "Ahmed Nabil's phone"; the screen itself never says whose phone, and S-19 never shows the courier's name anywhere. |
| W-304 | MINOR | S-20 all rows | 360 | The word "Received" is printed on every row, ticked or not, so an unticked row reads as already received. |
| W-305 | MINOR | S-18 header and amounts | 360 | Header back link "رجوع" is 16 px and underlined through the letters, looks cramped next to the 24 px title. Amounts show as "ج.م 50" (number at the far left, currency to its right); Arabic readers may expect "50 ج.م". Needs a native-speaker check; I only saw how it renders. |

New by severity: BLOCKER 0, MAJOR 1, MINOR 5.

## (c) Does it hold together

F-03 English (S-01, S-15, S-17, S-19, S-20), clicked:
- S-01 mock-bar "courier Omar Saleh" (real click) -> S-15 `#state-confirm` (T1, banner, 8 parcels "Assigned") -> banner (real click) -> S-20 (0 of 8) -> Confirm with nothing ticked (real click) -> warning. Dead end by taps only (W-301); toolbar reaches 7 of 8 / 8 of 8 / success / success-short, which link back to S-15 (`#state-success-confirm` "You confirmed 8 of 8", or default).
- S-15 default -> parcel (S-17) -> Delivered -> Use expected -> Save (real clicks) -> S-15 saved view. Works, no query strings (W-302 caveat).
- S-15 "Cash and sync" -> S-19 default; "Send now" -> success (700, 7, 0 waiting, last sent 13:31); "Sign out" online -> S-01; offline Sign out -> warning "2 records are still on this phone" with "Stay here" / "Sign out anyway". Back goes to S-15. Verdict: clickable end to end except the S-20 confirm step.

F-03 Arabic (S-16, S-18): S-16 -> row -> S-18 (all states stay Arabic, Back and the offline/success buttons return to S-16, DOM hrefs). Works. Where the Arabic path leaves Arabic (Q-21, exact):
1. S-16 top-strip link "النقد والإرسال" -> `S-19.html` (and `S-19.html#state-offline`): English, left-to-right.
2. S-16 `#state-confirm` banner "أكّد استلام الطرود" -> `S-20.html`: English, left-to-right.
3. From S-19 and S-20, Back/"My parcels" go to S-15 (English list), not S-16.
4. S-01: the language toggle does nothing and no link leads to S-16, so Arabic cannot even be entered from sign-in.
5. Inside S-18 itself, one English sentence (W-300).
S-19 holds cash and Sign out, S-20 holds custody: the two money/custody screens are English only.

Sample data: S-15 / S-16 / S-17 / S-18 / S-19 / S-20 use the same names, ids, zones and statuses as the day table: NE-204890 Tarek Zaki COD 50, 204891 Mariam Adel, 204892 Samir Fouad (out for delivery at T2); 204871 Hanan, 204880 Sherif (350 expected, 300 collected, difference mark on S-17 done and S-18 done), 204881 Dina absent, 204882 Youssef, 204883 Nadia refused. Counts match S-11 (Omar 8; 3 / 3 / 2) and S-13 (expected 700, handed in 650, short 50; rows 350, 300, 50). T2 pending 0 / 650 / 5 and T2b pending 2 / 700 / 7 match on S-15, S-16 and S-19. Arabic names match their English twins. Not checked: S-11 Omar's expanded rows (only the counts were visible).

## (d) RTL visual check, S-16 and S-18 (`dir=rtl`, `lang=ar`)
- Alignment: rows, headings, cards, strip and buttons right-aligned and mirrored (screenshots S-16 default/offline, S-18 default/difference/delivered). Outcome buttons: Delivered at the right.
- Arrows: row chevrons on S-16 point left (forward in RTL); S-18 back chevron points right at the right edge, next to "رجوع". Mirrored correctly.
- Ids, phones, amounts: ids (`.pid`, `unicode-bidi: isolate`) read NE-204890 intact; phone "0000 000 0000" intact, left of the Call button; amount input `dir=ltr`, value left-aligned in the field (deliberate). Currency shows "ج.م 50" (see W-305).
- Mid-word breaks: none found on S-16 (rows 336 x 149, Arabic names and addresses whole) or S-18.
- English leak: W-300. Digits Western, consistent.

Measured at 360 (getBoundingClientRect; token 48 px): Back 64 x 48 (Arabic 61 x 48); "Cash and sync" 115 x 48 (Arabic 101 x 48); Sign out 69 x 48; Done-today summary 336 x 48; Call button 158 to 178 x 55 to 82; parcel rows 336 x 149 to 189; S-17 outcome buttons 162 x 84 / 162 x 72, Arabic 162 x 72; Save outcome, Confirm received, Send now, Retry (270 x 56), Sign in: 56 high; amount field 48; S-20 rows 336 x 86 with 24 x 24 checkbox (tapping the label ticked it); S-01 inputs 296 x 48. Mock-bar links are 44 high (not product UI). min_tap_target_px = 48.

Overflow: scrollWidth = innerWidth = 360 in all 68 states and in S-11/S-13 opened once. Console: only "Autofocus processing was blocked because a document's URL has a fragment" info lines; no errors or warnings.

## (e) DESIGN OBSERVATIONS (courier point of view)
- Outcome buttons are big (162 x 84), Save is 56 px full width, and the S-17 screen fits one phone screen: good for one-handed use. The "Done today" list is collapsed, so the working list is only the open parcels.
- The offline strip is a strong inverse bar and "N waiting to send" is on every screen, but the dot on its own line (W-108) looks like a bug; on S-15 the "Cash and sync" link inside the strip is the only route to S-19 and measures just 48 px tall.
- "Expected: 350 EGP" is now 18 px next to the field and "Use the expected amount" is a deliberate tap: right for a courier comparing cash in hand.
- S-17 saving online ends in the offline-looking S-15 view (W-302): the courier cannot tell "sent" from "kept on the phone"; the S-17 success page should say which.
- S-20 lists all 8 parcels with a "Received" word and a 24 px box; ticking 8 rows with one thumb is slow; consider "tick all I hold" only after a look, since pre-ticking was removed on purpose (D-fix-09).
- Arabic couriers hit English exactly at cash (S-19) and custody (S-20) (Q-21); the client should decide this before the trial.
- Phone number is now readable beside Call; with 30 parcels a day the Done list will grow, but it sits collapsed under "Done today (N)".
- Unfinished: S-01 role routing and language switch, S-20 ticks and count, the S-19 conflict screen names no courier or phone.

Verdict: fail (1 new MAJOR W-301; W-106 and W-103 still open).
