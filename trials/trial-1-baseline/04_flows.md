# Flows (ux-designer, fix round 1, 2026-12-03)
Basis: 03_requirements.md (84 requirements), 02_patterns (P-07 and P-08 are provisional hypotheses), 02_critique.md, and the fix-round findings C-xx, A11Y-xx, W-xx. Defaults used for Q-01 (weight bands, three zones, no pricing screens), Q-06 (three custody checks by count and tick-off), Q-07 (clerk/manager full phone for own office; courier own assigned only; finance none). Status names follow the Q-14 default list. Every sample name, amount, zone and phone value in this file is illustrative only (see "Shared sample data"); none is a client fact or a decision.

## F-01 Register a parcel and print a label (J1)   Serves: R-001, R-002, R-003, R-004, R-005, R-008, R-009, R-010, R-011, R-044, R-062, R-076, R-077, R-081
1. S-01 Sign in -> enter name, password, language -> role home: clerk lands on S-02 Lookup (S-03 if Arabic)   | fails: wrong credentials -> S-01 (error)
2. S-02 Lookup -> tap "Register parcel" (header link "Register parcel" is on every clerk screen) -> S-04 Register parcel (source preset to walk-in)
3. S-04 Register parcel -> fill sender, recipient, phone, address, weight, zone, COD yes/no (+amount); price appears -> tap "Save and print label" -> S-05 Parcel record (label sent to print; result state: success)   | fails: required field empty or phone invalid -> S-04 (error, field named, typed data kept) | fails: connection lost during save -> S-04 (error: not saved, data kept, save again creates one parcel) | fails: session ends while typing -> S-21 warns first; if ignored, S-01 then back to S-04 with typed data restored (F-07)
4. S-05 Parcel record -> label prints, "label not printed" cleared -> tap "Register next parcel" -> S-04 (empty)   | fails: printer unreachable -> S-05 (error: parcel saved, "label not printed", Retry print) -> retry succeeds -> S-05 (success)
5. Hub variant (volume, C-02): S-06 -> tap "Add parcel" -> S-04 with source preset to hub, sender and zone kept from the previous parcel of the batch and shown as editable -> tap "Save and next parcel" -> S-04 (next, batch counter) or "Back to batch" -> S-06 (parcel now in the list, unticked)   | fails: same as step 3

## F-02 Assign parcels to couriers and see who has what (J2)   Serves: R-012, R-013, R-014, R-015, R-016, R-017, R-077, R-081, R-082, R-083
1. S-01 Sign in -> enter name, password -> manager lands on S-09 Assign parcels   | fails: wrong credentials -> S-01 (error)
2. S-09 Assign parcels -> optionally filter by zone or COD marker; tick parcels (or "select all shown"; the button label "Assign N parcels" follows every tick); each courier in the chooser shows today's load -> choose courier, tap "Assign N parcels" -> S-09 (success: "3 parcels assigned to Omar Saleh, now 8 today", chooser loads and list updated in place, remaining parcels still listed)   | fails: no unassigned parcels -> S-09 (empty message) | fails: no couriers set up -> S-09 (blocked message, Assign hidden) | fails: no parcel ticked or no courier chosen -> S-09 (error, selection kept) | fails: save fails or connection lost -> S-09 (error, selection kept)
3. S-09 (success) -> tap "View who has what" (or header "Day view") -> S-11 Courier day view (counts already updated)
4. S-11 Courier day view -> open a courier -> see parcels and statuses -> (optional) tap "Move" on a parcel -> S-10 Reassign parcel (opens over S-11 with that parcel carried)   | fails: courier has no parcels -> S-11 (empty) | fails: parcel already delivered -> S-10 (error: cannot reassign)
5. S-10 Reassign parcel -> pick new courier, tap "Confirm move" -> S-11 (success line, counts of both couriers update: Ahmed Nabil 6 to 5, Karim Wael 6 to 7)   | fails: save fails -> S-10 (error, nothing moved)
6. Branch: handing parcels over physically continues in F-06 (S-07). From any step the header lookup box opens a parcel (F-05); every parcel identifier in lists is a link to S-05 (R-083).

## F-03 Courier records outcome and cash, online or offline (J3)   Serves: R-018, R-019, R-020, R-021, R-023, R-024, R-025, R-026, R-027, R-030, R-031, R-032, R-033, R-059, R-063, R-064, R-065, R-079, R-084
1. S-01 Sign in -> open link in phone browser, sign in, pick language -> courier lands on S-15 My parcels (S-16 if Arabic)   | fails: wrong credentials -> S-01 (error) | fails: no connection at first sign-in and no stored list -> S-01 (offline: needs a connection) | fails: connection lost after sign-in, list never loaded -> S-15 (error: list not loaded, not shown as "no parcels")
2. S-15 My parcels -> (first, if the banner shows) tap "Confirm parcels received" -> S-20 -> tick each parcel actually in hand (count starts at 0 of N) -> tap "Confirm received" -> S-15 (success line "You confirmed 8 of 8", banner gone)   | fails: ticked fewer than assigned -> S-20 (warning: manager will be told which are missing; confirm still allowed, creates short exception) | fails: offline -> S-20 (offline: saved on the phone, sent later) | fails: confirm fails -> S-20 (error, ticks kept)
3. S-15 My parcels -> tap a parcel -> S-17 Parcel outcome (nothing selected)   | fails: list could not be loaded before going offline -> S-15 (error, retry)
4. S-17 Parcel outcome -> tap one of Delivered / Absent / Refused / Wrong address; for Delivered COD, type the collected amount or tap "Use the expected amount" (the expected amount is shown as a reference, not recorded) -> tap "Save outcome" -> S-15 (success line "Saved on this phone, N waiting to send", parcel moves to "Done today")   | fails: Save with no outcome chosen -> S-17 (error: choose an outcome) | fails: COD delivered with no amount -> S-17 (error, not saved) | fails: amount differs from expected -> S-17 (difference must be acknowledged, then save) | fails: no connection -> S-17 (offline: saved on the phone, shown as pending, flow continues)
5. S-15 My parcels -> tap "Cash and sync" -> S-19 Cash and sync status   | fails: none beyond S-19 states
6. S-19 Cash and sync status -> tap "Send now" (or automatic on reconnect) -> S-19 (success: pending 0, "all sent")   | fails: send fails or connection drops -> S-19 (error: records kept, pending count unchanged) | fails: server rejects a record as conflicting -> S-19 (error: record kept, manager sees conflict in S-14)
7. Mistake: S-15 -> open a done parcel -> S-17 (shows the saved outcome and amount) -> correct outcome or amount -> S-15   | fails: day already closed -> S-17 (error: ask manager)
8. Session: the courier is never signed out by inactivity while the phone holds unsent records or is offline with a stored list (R-084); S-21 is never shown on S-15..S-20. Manual "Sign out" on S-19 warns first when records are pending and keeps them on the phone.   | fails: stored list missing and offline -> S-01 (offline message)

## F-04 End-of-day cash reconciliation (J4)   Serves: R-029, R-034, R-035, R-036, R-037, R-038, R-039, R-040, R-041, R-042, R-043, R-075, R-080, R-081, R-083
1. S-09 Assign parcels (manager home) -> tap "Cash reconciliation" in navigation -> S-12 Cash reconciliation   | fails: day data not loaded -> S-12 (error, retry) | fails: role not permitted -> S-12 (permission-denied)
2. S-12 Cash reconciliation -> read the progress line ("2 of 3 hand-ins recorded") and the mismatches listed first -> type the cash a courier handed in on that courier's row, tap the row's "Save" -> S-12 (row updated in place: status in words, short and over totals update; a courier not yet handed in stays "not yet handed in" with no difference)   | fails: amount invalid -> S-12 (error on that row, typed value kept) | fails: courier has unsynced records -> S-12 (flag shown, cannot show balanced) | fails: day closed -> S-12 (error: closed, reopen needed) | fails: no COD that day -> S-12 (expected 0, can close)
3. Optional drill-down: S-12 -> open a courier name -> S-13 Courier cash detail -> read parcels behind the figure (ids link to S-05), enter hand-in -> tap "Save hand-in" -> S-12 (success line for that courier; "Back to reconciliation" and "Next courier to check" links on S-13 also lead back)   | fails: amount invalid -> S-13 (error) | fails: day closed -> S-13 (error: closed, reopen needed) | fails: parcel without outcome -> S-13 (listed under "no outcome yet", link to S-08)
4. S-12 Cash reconciliation -> tap "Close day" (visible from the default state; active only when no item blocks it; the line beside it says what blocks) -> S-12 (success: closed, figures locked)   | fails: open items remain -> S-12 (error: lists what blocks) | fails: reopen without a reason -> S-12 (reopen error, reason required) -> reopen with reason -> S-12 (reopened state, reason recorded)

## F-05 Where is parcel X (J5)   Serves: R-044, R-045, R-046, R-047, R-048, R-049, R-058, R-070, R-076, R-081, R-083
1. Any clerk or manager screen -> type identifier (or phone or name) in the header lookup box, press Enter (S-02 itself has the large box) -> S-02 (result card: status, holder, last update; one entry and one confirm)   | fails: no match -> S-02 (no-match message repeating the text, no guess) | fails: connection lost -> S-02 (error, retry) | fails: other office's parcel -> S-02 (status and holder only, no phone)
2. S-02 Lookup (or any identifier link in a list) -> tap "Open parcel" or the identifier -> S-05 Parcel record -> read history -> "Back" returns to the screen the user came from with its content kept   | fails: not permitted -> S-05 (permission-denied)
3. Arabic users run the same steps on S-03 (Arabic managers: S-09 to S-14 have no Arabic yet, Q-21).
4. Couriers have no lookup (R-059, R-061); identifiers on S-15..S-20 are plain text.

## F-06 Custody handover and receiving checks (hub to office, office to courier, courier back to office)   Serves: R-050, R-051, R-052, R-053, R-054, R-055, R-056, R-057, R-078
1. S-06 Hub batch check -> enter expected count N (from the hub's paperwork, assumed, Q-05/Q-06); add parcels not yet in the system with "Add parcel" (F-01 step 5); list opens with 0 of N ticked -> tick each parcel physically in hand -> tap "Close batch" -> S-06 (success: "6 of 6 received, 6 parcels now waiting for assignment", primary "Start next batch"; a manager also gets "Assign parcels" -> S-09)   | fails: received fewer or extra -> S-06 (error: short or extra exception created, "Close batch with exception" -> S-06 success naming exception EX-102; a clerk sees "the manager will see it", no link to S-14) | fails: connection lost -> S-06 (error, ticks kept) | fails: no expected count -> S-06 (error: enter the count first)
2. S-09 Assign parcels -> after assignment tap "Hand over to courier" -> S-07 Courier handover check   | fails: nothing assigned for that courier -> S-07 (empty)
3. S-07 Courier handover check -> the courier confirms on phone S-20 (count 0 of N until then); desk sees the courier's count arrive -> tap "Confirm handover" -> S-07 (success: matched, parcels become out for delivery; "Hand over to the next courier")   | fails: courier confirms fewer -> S-07 (error: short-by-N exception names parcels; unconfirmed parcels stay assigned) | fails: courier phone offline or no signal -> S-07 (offline: waiting message, or "Courier confirms here at the desk": courier checks the parcels in hand and the desk ticks, recorded as "confirmed at the desk")
4. S-08 Return check (evening; clerk or manager) -> choose courier, list opens with 0 of N returned -> tick parcels actually handed back, compare with not-delivered outcomes -> tap "Confirm returns" -> S-08 (success: "3 of 3 returned, held by the office", primary "Next courier"; a manager also gets "Cash reconciliation" -> S-12)   | fails: a parcel neither delivered nor returned -> S-08 (error: exception raised naming it) | fails: courier has unsynced records -> S-08 (flag, check waits) | fails: save fails -> S-08 (error, ticks kept)
5. S-14 Exceptions (manager) -> open exception -> choose resolution (found, confirmed lost, other + note; nothing preselected) -> tap "Save resolution" -> S-14 (success: leaves open list; lost count updated if confirmed lost)   | fails: no resolution chosen -> S-14 (error) | fails: no open exceptions -> S-14 (empty)

## F-07 Office session warning, and couriers never locked out with unsent work (R-062, R-084)   Serves: R-062, R-084
1. Any clerk or manager screen -> after 13 minutes of inactivity -> S-21 Session warning (modal: "You will be signed out in 2:00", primary "Stay signed in")
2. S-21 -> tap "Stay signed in" -> the screen underneath, 15 minutes restarted, nothing lost (success)   | fails: connection lost while extending -> S-21 (error: could not extend; typed data kept) | fails: warning ignored -> S-01 (error: session ended, name field filled)
3. S-01 -> sign in as the same user -> the interrupted screen with typed data restored (for example S-04 with its values), not the role home   | fails: a different user signs in -> that user's role home; the earlier draft is discarded, not shown
4. Courier: S-15 to S-20 never show S-21 and never end the session by inactivity while records are pending or the phone is offline with a stored list (R-084); after all records are sent the Q-22 rule applies (open; default none in the trial).

# Information architecture
```
Sign-in destination by role (S-01, role comes from the account, not from a choice on the page):
  clerk   -> S-02 Lookup (S-03 in Arabic)
  manager -> S-09 Assign parcels (no Arabic yet, Q-21)
  courier -> S-15 My parcels (S-16 in Arabic)
  after a session ended -> the interrupted screen, not the role home (F-07)

Clerk (desktop, shared PC)      navigation (5): Find a parcel, Register parcel, Hub batch, Hand over to courier, Return check
  Home = S-02 Lookup (S-03 in Arabic)        reason: job 5 and first-hour training; one box is the landing task
    S-04 Register parcel -> S-05 Parcel record   reason: job 1 is a loop, "Register next" returns to the form
    S-06 Hub batch check                          reason: the clerk checks hub deliveries without the manager (R-051)
    S-07 Courier handover check                   reason: handing parcels to couriers is shared clerk/manager work
    S-08 Return check                             reason: shared like S-07; whoever is at the desk when couriers return can count (Q-06 open)
Manager (desktop)               navigation (5): Assign parcels, Day view, Return check, Cash reconciliation, Exceptions
  Home = S-09 Assign parcels                   reason: first morning job; shows waiting parcels and courier loads
    S-10 Reassign (modal from S-11)
    S-11 Courier day view                      reason: "who has what" next to assignment
    S-08 Return check                          reason: precedes reconciliation
    S-12 Cash reconciliation -> S-13 Courier cash detail   reason: evening job, mismatches first, hand-ins entered in the list
    S-14 Exceptions and lost count             reason: day's problems and the lost-parcel measure
  Reached by link, not in navigation: S-07 ("Hand over to courier" on S-09 and S-11) and S-06 ("Check a hub batch" on S-09 empty state); S-02 and S-05 via lookup.
  Header lookup box on every clerk and manager screen S-02 to S-14 (R-044, R-081); identifiers in lists are links to S-05 (R-083).
Courier (phone, browser)        no menu
  Home = S-15 My parcels (S-16 Arabic)         reason: the working list; outcome is one tap away
    S-20 Confirm parcels received (banner on S-15 until done; no Arabic twin yet)
    S-17 Parcel outcome (S-18 Arabic)
    S-19 Cash and sync status (one fixed link on S-15; no Arabic twin yet; holds manual "Sign out")
Shared: S-01 Sign in and language; S-21 Session warning (office roles only).
Role access: clerk opening S-09..S-14 sees permission-denied naming the office manager; manager may open S-02, S-04..S-08 where listed above; courier opens only S-15..S-20.
Navigation: desktop has a left-hand list of the role's areas (5 items) and the lookup box in the header; phone has no menu, only back and one link to S-19.
```

# Shared sample data
Every screen and every state in the mockups must read from this table. All names, amounts, zones, times and phone formats are illustrative sample values only (labelled "sample" in the mockup notes); the currency is a variable (Q-18) and the table writes plain numbers. Nothing here is a client fact (C-17). Amounts display through the currency token; phone values use an obviously fake format (for example "0000 000 0000") and no `tel:` link to a real number.

People (sample): clerk Mona Hassan; manager Samia Rashid (office "sample office"); couriers Omar Saleh, Ahmed Nabil, Karim Wael. Zones: Zone 1, Zone 2, Zone 3. Statuses are the Q-14 default list.

Snapshots. Each screen shows exactly one snapshot; the toolbar of the mockup names it.
| Snapshot | Time | Screens |
|---|---|---|
| T0 | 07:50 hub batch | S-06 |
| T1 | 08:30 morning assignment, 08:45 handover | S-09, S-07, S-20 (S-15 banner) |
| T1n | 09:10 new parcel | S-04, S-05 from registration (new parcel NE-204900, walk-in, not in the day table; it is registered after S-09's 08:30 list) |
| T2 | 13:00 midday, phones online | S-02, S-03, S-05 from lookup, S-10, S-11, S-15, S-16, S-17, S-18, S-19 |
| T2b | 13:30 Omar's phone offline | offline and pending states of S-15..S-20 |
| E1 | 17:30 returns | S-08 |
| E2 | 18:00 cash | S-12, S-13, S-14 |

The day table (20 parcels). COD = amount to collect; collected = amount the courier typed or confirmed; "-" = none.
| Courier (final) | Parcel | Recipient (sample) | COD | Outcome | Collected | Notes |
|---|---|---|---|---|---|---|
| Omar Saleh | NE-204871 | Hanan Ali | 350 | delivered | 350 | carried over from yesterday |
| Omar Saleh | NE-204880 | Sherif Adel | 350 | delivered | 300 | difference mark: 50 less than COD |
| Omar Saleh | NE-204881 | Dina Mostafa | - | absent | - | returned at E1 |
| Omar Saleh | NE-204882 | Youssef Karam | - | delivered | - | |
| Omar Saleh | NE-204883 | Nadia Fawzy | 120 | refused | - | returned at E1 |
| Omar Saleh | NE-204890 | Tarek Zaki | 50 | delivered | 50 | assigned at T1; saved on phone at T2b (pending) |
| Omar Saleh | NE-204891 | Mariam Adel | - | delivered | - | assigned at T1; saved on phone at T2b (pending) |
| Omar Saleh | NE-204892 | Samir Fouad | - | wrong address | - | assigned at T1; returned at E1 |
| Ahmed Nabil | NE-204860 | sample | 250 | delivered | 250 | |
| Ahmed Nabil | NE-204861 | sample | 150 | delivered | 150 | |
| Ahmed Nabil | NE-204862 | sample | - | delivered | - | outcome only on the phone at E2 (unsynced) |
| Ahmed Nabil | NE-204863 | sample | - | absent | - | outcome only on the phone at E2 (unsynced) |
| Ahmed Nabil | NE-204893 | Laila Hosny | 200 | none | - | assigned at T1; "no outcome yet" at E2 |
| Karim Wael | NE-204850 | sample | 500 | delivered | 500 | |
| Karim Wael | NE-204851 | sample | 250 | delivered | 250 | |
| Karim Wael | NE-204852, 204853, 204854 | sample | - | delivered | - | |
| Karim Wael | NE-204894 | Rania Saeed | - | delivered | - | moved from Ahmed Nabil to Karim Wael at T2 (the S-10 example) |
| Karim Wael | NE-204895 | Khaled Nour | - | delivered | - | assigned at T1 |

Load counts. T1 before assigning: unassigned 6 (NE-204890..204895, zones 1 to 3; COD on NE-204890 and NE-204893); Omar 5, Ahmed 4, Karim 5. T1 after assigning 3 to Omar: Omar 8, unassigned 3 (later NE-204893 and 204894 go to Ahmed, NE-204895 to Karim: Ahmed 6, Karim 6). T2 before the move: Omar 8, Ahmed 6, Karim 6; after the move of NE-204894: Ahmed 5, Karim 7. Day total 20.
T2 per courier (delivered / out for delivery / not delivered): Omar 3 / 3 / 2 (absent NE-204881, refused NE-204883); Ahmed 2 / 4 / 0 (before the move; NE-204894 still with Ahmed); Karim 4 / 2 / 0 (before the move).
Statuses at T2 for Omar's parcels: NE-204871, 204880, 204882 delivered; NE-204881 absent; NE-204883 refused; NE-204890, 204891, 204892 out for delivery (handover matched 08:50 and each shows "out for delivery" on S-02, S-11, S-15 alike).
Hub batch (T0): expected 6, parcels NE-204890..204895, 0 of 6 at opening, 6 of 6 at close; error example 5 of 6 (short by 1, NE-204895 unticked, exception EX-102).
Handover (T1, Omar): assigned 8, courier confirmed 0 of 8 at opening, 8 of 8 matched; error example 7 of 8 (short by 1, NE-204892).
Courier phone (Omar): T2 online: pending 0, outcomes saved today 5, collected so far 650. T2b offline: NE-204890 and NE-204891 saved on phone, pending 2, outcomes saved 7, collected so far 700. At E2 the phone holds 700 and S-13 expects 700, so "cash to hand in" on S-19 equals S-13's expected figure, never the hand-in.
Return check (E1, Omar): not delivered 3 (NE-204881 absent, NE-204883 refused, NE-204892 wrong address), opening 0 of 3; error example 2 of 3. Karim: nothing to return (empty). Ahmed: waits (unsynced). After confirm, Omar's three parcels read "returned to office" (E2).
Cash (E2):
| Courier | Expected | Handed in | Difference | Status |
|---|---|---|---|---|
| Omar Saleh | 700 | 650 | short 50 | short |
| Karim Wael | 750 | 780 | over 30 | over |
| Ahmed Nabil | 400 (records received so far) | not yet handed in | none shown | pending; flags: 2 records still on the phone, 1 parcel with no outcome |
Office totals: expected 1850; handed in so far 1430; short 50; over 30 (stated separately, never netted); not yet handed in: 1 courier (400 expected). Progress: 2 of 3 hand-ins recorded. Close day blocked by: 1 courier not yet handed in, 2 records on the phone, 1 parcel with no outcome. Omar's parcels behind 700: NE-204871 350, NE-204880 300 (difference mark), NE-204890 50. Omar's "no outcome yet": none (earlier mockup's NE-204899 is removed). Ahmed's "no outcome yet": NE-204893.
Exceptions (E2): EX-101 open 1 day: NE-204780, step hub, last holder hub batch H-0412 (earlier-day sample parcel outside the day table); conflict: NE-204894 (Ahmed Nabil's record "absent" arrived after the parcel was moved to Karim Wael; both kept); cash difference: Omar Saleh 50. Confirmed lost this month, own office: 2. EX-102 (hub batch at T0 error example) appears on S-14 only if that example is chosen; the default list shows EX-101 only.
Sample lookup parcel (T2): NE-204892, Samir Fouad, Zone 2, out for delivery, held by Omar Saleh, updated 08:50; history: registered 07:40 (hub batch H-0413, Mona Hassan), received at office 07:55, assigned 08:32 (Samia Rashid), out for delivery 08:50; SMS "sent" for out for delivery. Newly registered parcel (T1n): NE-204900, walk-in, status registered, label printing, price and weight sample.
Parcel-id rule: an id has one status per snapshot; if a mockup needs a status not in this table it must add a row here first.

# Status to colour rule
Categories only; the design system picks the actual colours and must pair every status with its word (R-036, R-073). Brand orange is a brand colour and is never used for a status or error chip (C-14).
- Neutral (nothing to do): registered, received at office, assigned, returned to office, saved on phone, label printed, SMS sent, closed day.
- In progress: out for delivery, sending, waiting for the courier's confirmation.
- Done / good: delivered, balanced, matched, all sent, 0 pending.
- Normal non-delivery outcomes shown as neutral (words carry the meaning): absent, refused, wrong address. Refused is an outcome, not an alarm.
- Needs action: short, over, not yet handed in, records still on the phone (unsynced), no outcome yet, open exception, conflict, SMS not sent, label not printed, short or extra at a check, lost.
- Error banner (a task failed): same family as needs action, with an icon and words (A11Y-20).
- Offline indicator: its own strong neutral (inverse bar), not a warning colour.

# Fix round 1 decisions
- D-fix-01 Role routing (W-50, W-103, C-11). Sign-in goes to the role home from the account: clerk S-02, manager S-09, courier S-15 (Arabic twins S-03 and S-16). Exception: after a session ended, S-01 returns to the interrupted screen (R-062 restores typed data). The mockup needs one sign-in per role (three buttons or three sample accounts labelled "sample"), not one hard-wired target.
- D-fix-02 Lookup from anywhere (R-081, R-083, C-09). Header lookup box on S-02 to S-14; it opens the S-02 result page (one entry, Enter). Parcel ids are links to S-05 on S-02, S-05 (history lines), S-06 to S-14. Courier screens show ids as plain text. Back returns to the origin screen with its state kept.
- D-fix-03 S-08 owner (W-04). Shared by clerk and manager (like S-07); nav follows the signed-in role. Reason: the brief does not say who stands at the desk in the evening (Q-06); R-053 does not restrict it.
- D-fix-04 Close and confirm results (W-02, W-03). "Close batch" and "Close batch with exception" lead to an S-06 success state; "Confirm returns" to an S-08 success state; neither sends a clerk to a manager-only screen. A manager gets an extra link to S-09 or S-12. A clerk sees exception ids in words only because S-14 is manager-only.
- D-fix-05 Assign result (W-52, R-082). I did not send "Assign" to S-11 as the brief said: R-082's acceptance needs the load to read 17 "without leaving the assignment step". Assign keeps the manager on S-09 with a success line, updated loads and the remaining list; "View who has what" opens S-11 with the updated counts. Confirm move returns to S-11 with a success line (W-54). The N-selected count and button label follow each tick and each "select all shown" (W-51, describe behaviour only).
- D-fix-06 S-13 and Close day (W-55, W-56). S-13 Save returns to S-12 with a success line; S-13 also has "Back to reconciliation" and "Next courier to check". "Close day" is visible in S-12's default state, inactive with the reason beside it until nothing blocks it.
- D-fix-07 Inline hand-in (C-05). Each S-12 courier row takes the handed-in amount and a Save; the row re-sorts (mismatches first) and a progress line "N of M hand-ins recorded" is shown. S-13 stays as the drill-down for the parcels behind a figure. This removes a page round-trip per courier. Not measured; R-043's timed test is still the proof.
- D-fix-08 Per-courier load and filter (R-082, C-10). The S-09 courier chooser shows each courier's load today and updates after Assign. Zone filter and COD filter on the list; "select all shown" follows the filter. S-11 collapsed rows show delivered / out for delivery / not delivered counts.
- D-fix-09 Custody starts at zero (R-078, C-04, W-105). S-06, S-07, S-08 and S-20 open with nothing ticked and "0 of N"; no pre-filled demo state. Confirm with fewer than N raises the exception; 0 of N is not "all received".
- D-fix-10 No pre-filled outcome or cash (R-079, R-020, C-08). S-17 and S-18 open with no outcome selected; saving at once says "choose an outcome". The amount field appears only after Delivered on a COD parcel and is empty; the expected amount is a reference at body size; "Use the expected amount" is a deliberate tap that fills the field visibly; amounts that differ need acknowledgement.
- D-fix-11 Pending is not a shortage (R-080, C-06). A courier without a hand-in reads "not yet handed in" with no difference; totals show short and over separately plus the count of couriers left out; no netting.
- D-fix-12 Sessions (R-062, R-084, A11Y-05, C-07). Office roles: S-21 modal at 13 minutes (2 minutes left, one-action "Stay signed in"), typed data restored after re-sign-in for the same user only (a shared PC must not show one user's draft to the next; the next user's sign-in discards it). Couriers: no inactivity sign-out while records are pending or the phone is offline with a stored list; no warning modal on courier screens. After everything is sent the rule is Q-22 (trial default: none); manual sign-out on S-19 warns when records are pending and never deletes them. Typed 15 and 2 minutes are assumed figures (Q-16, Q-22).
- D-fix-13 Forms (W-102, W-104, W-105, W-06, W-63). Every product form is a POST-style submission with a named result state (listed per screen). Mockups must not use GET forms or query strings; passwords, phone numbers, addresses and amounts never appear in a URL (stated in 04_screens.md preamble).
- D-fix-14 One data table (W-53, W-56, W-107, W-55, W-05, C-11, C-17). See "Shared sample data"; every contradiction named in the findings is replaced (for example NE-204871 is delivered at T2 on every screen; S-19 shows what was collected, equal to S-13's expected figure at the matching time).
- D-fix-15 Colour rule (C-14). See "Status to colour rule"; categories only, no colour values.
- D-fix-16 Hub volume (C-02, R-010, R-003). Lightest design that fits: the source is preset by the entry route (walk-in on S-04, hub when S-04 is opened from S-06), which cuts the keystroke-free choices to zone and COD (R-010 allows 2); sender and zone are kept from the previous parcel of the batch (visible and editable) with "Save and next parcel". S-06's list is the parcels registered or entered for the batch; it is not a hub feed (Q-05 default). This cannot reach 350 parcels a day at 90 seconds each (about 8.75 hours); real volume relief needs a hub manifest or import, which R-003 and Q-05 do not give. Listed in OPEN, not designed.
- D-fix-17 Handover stall (C-03). If the courier's phone is offline at the desk, S-07 offers "Courier confirms here at the desk" (courier checks, desk ticks, recorded "confirmed at the desk"), so the morning does not stall. Marked provisional like P-08.
- D-fix-18 S-14 (C-12, C-13, W-59). Resolution starts with nothing selected and shows the parcel and last holder; conflict action and COD override are separate cards; the 14-office view is deferred (R-056 changed), only the own-office monthly count is shown.
- D-fix-19 New screen S-21 Session warning (one modal; R-062). Success pages are states of existing screens, not new screens. Arabic: no new Arabic screens (Q-21); twins S-03, S-16, S-18 are kept in sync and noted in 04_screens.md; S-19, S-20, S-21 and the office screens have no Arabic twin.

# OPEN (assumptions, requests)
- Q-01 default: weight bands and three zones; price table is read-only here; no pricing screens.
- Q-06 default: the three custody checks are count and tick-off; no manifest or scanner is assumed.
- Q-07 default: clerk and manager see the phone for own-office parcels; courier only own assigned; finance has no screen in this slice.
- A-ux-01 (assumed): sign-in, language choice and session end after 15 minutes of inactivity share one screen S-01; the warning is S-21 (changed in fix round 1).
- A-ux-02 (assumed): the courier confirms receipt on the phone (S-20) while the clerk or manager compares at the desk (S-07); desk fallback per D-fix-17.
- A-ux-03 (assumed): S-08 is shared clerk and manager (D-fix-03); confirm with the client (Q-06).
- A-ux-04 (assumed): a manager's lookup result opens on S-02 and S-05 (reused); Arabic managers see English S-09..S-14 until Q-21 is decided.
- A-ux-05 (assumed): the expected hub count at S-06 comes from the hub's paperwork typed by the clerk; if the client has a hub manifest, S-06 should import it (Q-05).
- A-ux-06 (assumed): the typed-data draft is kept on the office PC for the same user only and discarded for another user (shared PC privacy); confirm with the client (Q-22).
- Q-21 (open, client): Arabic coverage. S-16 still links to English S-19 and S-20; S-03 still links to English S-04, S-05, S-06, S-07, S-08; no Arabic for S-01 role homes of manager and office screens. I did not add Arabic screens.
- Request to requirements-analyst: R-006 label content is should; the label itself is not a screen here (print preview shown inside S-05).
- Request to requirements-analyst: R-010 (90 s per walk-in) cannot be met for 350 hub parcels a day by keying (D-fix-16); decide whether a hub import belongs in a later slice.
- Request to ui-designer: group two chips per courier row on their own line under id and name (W-100, W-101); keep expected amount at body size (R-079); prototype link wiring per this file, no GET forms.
