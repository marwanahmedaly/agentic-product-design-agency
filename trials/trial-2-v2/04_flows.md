# 04_flows.md - Nile Express ERP core slice (TRIAL 2, SIMULATED client)
Owner: ux-designer. Date: 2026-12-04. Round 1, fix round 1. Inputs: 03_requirements.md, 02_patterns/ (P-01..P-09), 02_critique.md, 00_strategy.md (T1..T5), 01_brief.md.
Labels: `default (Q-xx)` means I used the proposed default of that open question; it is NOT a client decision. `D-5x` means a design decision of mine, not the client's. `A-5x` means an assumption of mine.
Counting rule (from 00_strategy.md): each tap, click or screen change counts; typing does not. Assumption A-55: moving between text fields with Tab or Enter counts as typing, and the first field of a form has focus on arrival. Assumption A-57: pressing Print in the browser's own print dialog counts as one interaction (it is not our control but the clerk has to do it).
Every user action in the flows below is an in-product control. The steps that are conditions rather than controls (F-10 steps 2, 4 and 6; F-19 steps 2 and 3; F-27 step 6) and the failure states that need a real-world condition are listed in 04_screens.md section "States reachable only from the review bar".
Language: every flow is the same in Arabic and English. Switching language (F-20) is a header control on every screen; the screen stays the same and only reading direction and words change (D-50, A-61).

## F-01 Register a walk-in parcel and print its label (T2)   Serves: R-001, R-003, R-004, R-005, R-007, R-008, R-063, R-081, R-087
1. S-01 Sign-in -> sign in as clerk -> S-05   | fails: wrong password -> S-01 (error); account locked -> S-01 (error, wait time shown); no connection -> S-01 (error)
2. S-05 Clerk home -> tap "Register a parcel" (interaction 1) -> S-06   | fails: first-time user with no parcels sees the start state naming this action (R-081), no failure
3. S-06 Register parcel -> tap origin "Walk-in" (2); type sender, recipient name, phone, address, weight; tap zone (3); tap cash on delivery "Yes" or "No" (4) and type the amount if Yes; read the price line -> S-06   | fails: user leaves to look up a parcel -> S-09 and returns with draft kept (F-02 step 3); idle timeout -> S-02 then S-01 and draft discarded (F-19)
4. S-06 Register parcel -> tap "Save and print label" (5) -> S-07 and the browser print dialog opens   | fails: required field empty -> S-06 (error naming each missing field); phone not valid -> S-06 (error beside the field); COD Yes with amount 0 or empty -> S-06 (error); no connection or server fails -> S-06 (error: not saved, nothing lost, try again); double click -> one record only (R-087)
5. Browser print dialog -> press Print (6) -> S-07 shows "label sent to printer"   | fails: dialog cancelled, printer off or no printer -> S-07 (error: label not printed, parcel is saved, "Print again" with nothing retyped, R-005)
6. S-07 Parcel registered -> tap "Register next parcel" -> S-06 (empty form)   | fails: none (navigation only)

## F-02 Answer "where is parcel X?" by ID (T1)   Serves: R-010, R-011, R-013, R-014, R-046, R-053, R-055, R-056, R-057, R-059, R-083, R-087
1. Any office screen (S-05, S-06, S-07, S-09, S-10, S-12, S-13, S-14, S-15, S-16, S-17, S-19, S-20, S-22, S-24) -> click the lookup field in the header (interaction 1) and type the ID (a scanner that types works the same, default Q-14) -> same screen
2. Same screen -> press Search or Enter (2) -> S-09 Parcel detail (single exact match, status, holder, office and last update visible without scrolling)   | fails: no parcel with that ID -> S-10 (empty: typed value shown and kept, next steps in words); no connection -> S-10 (error: no connection, typed value kept, Retry); parcel of another office -> S-09 (limited view: status, holder and last update only, no phone, no cash; default Q-26); role not allowed to see it -> S-03
3. S-09 Parcel detail -> when the clerk came from S-06 tap "Back to registration" (optional, not counted in T1) -> S-06 (draft fields intact)   | fails: session ended meanwhile -> S-01 and draft discarded (R-009)

## F-03 Find a parcel when the caller has no ID   Serves: R-012, R-013, R-014, R-057, R-059
1. Any office screen -> click the lookup field (1), type a full phone number or a sender name -> same screen
2. Same screen -> press Search or Enter (2) -> S-10 Lookup results (rows show ID, recipient name, date and status, newest first; phone not shown in the list)   | fails: nothing found -> S-10 (empty: says what to check); no connection -> S-10 (error, Retry); a single exact ID is typed -> goes straight to S-09 (F-02)
3. S-10 Lookup results -> tap the matching row (3) -> S-09 Parcel detail   | fails: parcel belongs to another office and the search was by name -> not in the list (only own office parcels; default Q-26)
4. Count: 3 interactions plus typing; requirement R-012 allows 4.

## F-04 Receive a batch from the hub and confirm parcel by parcel   Serves: R-002, R-017, R-047, R-090, R-004, R-005, R-087
1. S-05 Clerk home -> tap "Receive a hub batch" (1) -> S-12   | fails: user role not allowed -> S-03
2. S-12 Hub batch receipt (no open batch) -> type the count the hub says it sent (default Q-23: paper or spoken count, no IDs known in advance), tap "Start batch" (2) -> S-12 (batch open, 0 of N received)   | fails: count empty or not a number -> S-12 (error beside the field)
3. S-12 Hub batch receipt -> tap "Register next hub parcel" (3) -> S-06 in hub mode (origin set to Hub for the batch; header shows "parcel 1 of N")
4. S-06 Register parcel (hub mode) -> type the fields; tap zone; tap cash on delivery; tap "Save and register next" (per parcel: 3 interactions, default Q-34) -> S-06 (empty form, counter moved on; saving the parcel in a batch records it as received by this user and time, D-51, default Q-45)   | fails: same validation and no-connection errors as F-01 step 4 -> S-06 (error); more parcels than the hub count -> S-06 (notice: more than the hub said, batch count not changed, still saved)
5. S-06 Register parcel (hub mode) -> tap "Back to batch" -> S-12 (list of received parcels, "18 of 20 received")
6. S-12 Hub batch receipt -> tap "Finish batch" -> S-12 (all received: summary with received count, who and when; no shortfall record). Fewer than the hub count -> S-12 (shortfall form: sent, received, missing; type the hub's claim and the office's claim) -> tap "Finish and record shortfall" -> S-12 (summary and open shortfall record, no parcel ID invented, no one named as responsible; F-26)   | fails: a claim empty -> S-12 (error beside the field); no connection or save fails -> S-12 (error: batch not finished, typed claims kept)
7. S-12 Hub batch receipt -> tap "Print labels for this batch" -> browser print dialog -> S-12 (default Q-47: hub labels are printed together at the end so the per-parcel count stays at 3)   | fails: print fails -> S-12 (error: labels not printed, retry; each parcel keeps the mark "label not printed", R-005)

## F-05 Assign parcels to a courier (T4)   Serves: R-015, R-016, R-017, R-019, R-020, R-048, R-059, R-087
1. S-14 Manager home -> tap "Assign parcels" -> S-15   | fails: clerk tries it -> S-03 (permission denied)
2. S-15 Assign parcels -> tick parcel 1 (interaction 1), tick parcel 2 (2), tick parcel 3 (3); the count of unassigned parcels is already visible   | fails: no unassigned parcels -> S-15 (empty); no couriers -> S-15 (empty: ask for a courier account, default Q-16); parcel received not confirmed -> not in the assignable set, listed under "not received yet" with the reason (R-017)
3. S-15 Assign parcels -> tap a courier in the list (4; the list shows each courier's parcels held and COD value held, R-016) -> S-15 (button reads "Assign 3 parcels to <courier>")   | fails: courier over the usual number (default Q-38 = 40) -> notice beside the button, assigning stays allowed (R-020)
4. S-15 Assign parcels -> tap "Assign 3 parcels" (5) -> S-15 (success: the courier's count and COD value held updated; parcels show "assigned, not confirmed")   | fails: a parcel changed meanwhile -> S-15 (error naming the parcel, other selections kept); no connection or server error -> S-15 (error: nothing assigned, try again)
5. Count: 5 interactions for 3 parcels; budget 6.

## F-06 Reassign parcels to another courier   Serves: R-016, R-018, R-029, R-057, R-087
1. S-16 Couriers -> tap a courier row (1) -> S-17
2. S-17 Courier's parcels -> tick the parcels to move (2) and tap "Reassign" (3) -> S-18   | fails: a parcel already has an outcome -> not tickable, line says it needs a correction (R-018)
3. S-18 Reassign sheet -> tap the new courier (4), tap "Move parcels" (5) -> S-17 (success: both couriers' counts updated, history entry with from, to, time and manager)   | fails: save fails -> S-18 (error: nothing moved, try again); the first courier's phone is offline -> move is saved and that phone updates when online; a late outcome from it becomes a conflict (F-18)

## F-07 Courier confirms the morning handover   Serves: R-048, R-025, R-026, R-032, Q-24 default
1. S-27 Courier list -> tap "Confirm handover" (shown while parcels are "assigned, not confirmed") -> S-28   | fails: list never loaded and no connection -> S-27 (error: list needs a connection)
2. S-28 Confirm handover -> tick each parcel the courier physically holds, or tap "Tick all" -> S-28 (default Q-50)   | fails: a parcel is not in hand -> left unticked
3. S-28 Confirm handover -> tap "Confirm N parcels received" -> S-27 (success: confirmed rows lose "not confirmed"; unticked parcels are marked "reported not received" and the manager sees each by name from S-14 on S-17; history records assigned and confirmed times, R-048; rows keep the same order on S-27 and S-28, D-59)   | fails: no connection -> saved on the phone and marked "not sent" (works offline, R-048); phone storage fails -> S-28 (error: not saved, try again)

## F-08 Courier records "delivered, cash on delivery, expected amount" (T3)   Serves: R-021, R-022, R-023, R-024, R-025, R-028, R-030, R-032, R-087
1. S-27 Courier list -> tap the parcel row (interaction 1) -> S-29
2. S-29 Courier parcel -> tap "Delivered" (2) -> S-30 (shows the expected amount as the amount that will be recorded)   | fails: parcel is not COD -> S-30 asks no amount
3. S-30 Confirm outcome and cash -> tap "Collected exactly <amount>, save" (3) -> S-27 (success: row marked "Delivered" and "not sent" when offline; progress and unsent count updated)   | fails: the amount differs -> tap "Amount is different" (3) -> S-31 -> type the amount collected, choose or type a reason, tap "Save" (5) -> S-27; save to the phone fails -> S-30 (error: not saved, try again)
4. Count: 3 taps; budget 4. The amount to be recorded is visible before the last tap. No typing on the happy path (default Q-19).

## F-09 Courier records absent, refused, wrong address or other   Serves: R-021, R-022, R-024, R-025, R-030, R-032
1. S-27 Courier list -> tap the parcel row (1) -> S-29
2. S-29 Courier parcel -> tap "Recipient absent" or "Refused" or "Wrong address" or "Other" (2) -> S-30 (summary; COD parcel shows "0 collected")   | fails: "Other" with an empty note -> S-30 (error: note needed, default Q-40)
3. S-30 Confirm outcome and cash -> tap "Save" (3) -> S-27 (success: row shows the outcome word and "not sent" when offline; the parcel stays held by the courier until the office confirms its return, R-049)   | fails: save to phone fails -> S-30 (error)

## F-10 Courier works offline and everything syncs by itself   Serves: R-025, R-026, R-027, R-028, R-029, R-030, R-061, R-066, R-084
1. S-27 Courier list (online, first load) -> list stored on the phone; screen states "list updated at <time>" -> S-27   | fails: slow load -> S-27 (loading, shown within 1 second); load fails and no stored list -> S-27 (error: needs a connection, no empty list shown as "no parcels")
2. S-27 Courier list -> phone goes offline; screen shows the offline banner and keeps the list -> S-27 (offline)
3. S-27 Courier list -> record outcomes as F-08 or F-09; each row reads "not sent" and the top shows "N not sent" -> S-27 (offline)   | fails: closing and reopening the browser -> S-27 shows the same list and marks (R-025)
4. S-27 Courier list -> connection returns; the phone sends by itself, in order, nothing to tap -> S-27 (success: marks clear, count reads 0)   | fails: connection drops during sending -> S-27 (sync-failed banner "data is safe, will retry") -> tap the banner -> S-33; parcel was reassigned, already closed or had its COD amount edited -> S-33 (conflict told in words) and the manager sees S-19
Note: steps 2 and 4 (going offline, automatic sending) and step 6 (session age) are conditions, not product controls; see 04_screens.md "States reachable only from the review bar".
5. S-27 Courier list -> tap the "not sent" count -> S-33 Unsent and sync problems (lists unsent outcomes and conflicts)   | fails: none (read-only screen)
6. S-27 Courier list -> courier session older than the maximum (default Q-16: 24 hours) and online -> S-01 (error variant: sign in again; unsent outcomes kept) -> S-27   | fails: sign-in fails -> S-01 (error)

## F-11 Courier corrects an outcome entered by mistake   Serves: R-031, R-030, R-051, R-087
1. S-27 Courier list -> tap the row of a parcel that already has an outcome (1) -> S-29 (shows the current outcome and "Correct outcome")
2. S-29 Courier parcel -> tap "Correct outcome" (2), then the new outcome (3) -> S-30
3. S-30 Confirm outcome and cash -> tap "Save correction" (4) -> S-27 (history keeps both entries)   | fails: the day is already closed (default Q-21) -> S-29 (error: ask the manager); save fails -> S-30 (error)

## F-12 Courier checks the cash to hand in   Serves: R-034, R-025, R-028
1. S-27 Courier list -> tap "My cash" (1) -> S-32 (total collected so far, unsent amounts marked "not sent")   | fails: no COD delivered yet -> S-32 (empty: 0 collected); list never loaded -> S-32 (error)
2. S-32 My cash -> tap Back -> S-27

## F-13 Reconcile cash and close the day (T5)   Serves: R-035, R-036, R-037, R-038, R-039, R-040, R-041, R-042, R-043, R-044, R-045, R-058, R-087
1. S-14 Manager home -> tap "Cash reconciliation" -> S-20 (rows for every courier; the start time is recorded)   | fails: clerk tries it -> S-03; day has 0 parcels -> S-20 (empty); day has 0 COD deliveries -> S-20 (empty: no cash due, closing still allowed)
2. S-20 Cash reconciliation -> type each courier's handed-in amount (typing, A-55); cash due, cash collected, the doorstep difference (with parcel ID and courier reason) and the hand-in difference then appear on the row, each difference with "short" or "over" and its kind (hand-in first, default Q-42) -> S-20   | fails: courier has unsent outcomes -> row marked "N outcomes not yet received", cash due and cash collected labelled provisional (R-042); S-16 shows the same courier with the count of unsent outcomes
3. S-20 Cash reconciliation -> for a row with a hand-in difference, click its manager-reason field (interaction 1) and type the reason -> S-20 (a doorstep difference needs no manager reason, A-35)   | fails: none until closing
4. S-20 Cash reconciliation -> tap "Check and close the day" (2) -> S-21 (before confirming, every doorstep difference is listed with courier, parcel ID, amount and courier reason, R-038)   | fails: a courier row that needs a hand-in is blank -> S-20 (error naming the courier); a hand-in difference without a reason -> S-20 (error naming the courier)
5. S-21 Close the day: final check -> if outcomes are unsent, click the manager-reason field and type it; handle each parcel still held without an outcome (choice "returned to office" or "carry over", 1 interaction each, default Q-21); then tap "Close day and lock" (3) -> S-22   | fails: unsent outcomes without a reason -> S-21 (error); parcel without a handling choice -> S-21 (error naming the parcel IDs); returns not confirmed are listed and need confirmation (F-15); save fails -> S-21 (error: not closed, nothing lost, try again)
6. S-22 Closed day record -> shows cash due, cash collected, doorstep differences, handed in, hand-in differences, both kinds of reason, start and close times -> S-22 (success)
7. Count: 3 interactions beyond typing for 3 couriers with one hand-in difference and one reason (budget 5); 2 with no hand-in difference, even with a doorstep difference. Unsent outcomes add 1, each unresolved parcel adds 1, each further hand-in reason adds 1.

## F-14 Add a correction to a closed day   Serves: R-043, R-051, R-088
1. S-22 Closed day record -> tap "Add correction" (1) -> S-23   | fails: clerk tries it -> S-03
2. S-23 Add correction -> type the new figure and the reason, tap "Save correction" (2) -> S-22 (history lists original figure, new figure, reason, user and time)   | fails: reason empty -> S-23 (error); save fails -> S-23 (error)

## F-15 Confirm parcels returned by couriers   Serves: R-049, R-041, R-051, R-087, R-092
1. S-05 Clerk home or S-14 Manager home -> tap "Confirm returns" (1) -> S-13   | fails: none waiting -> S-13 (empty)
2. S-13 Confirm returns -> tick the parcels physically back (2 and more) -> S-13
3. S-13 Confirm returns -> tap "Confirm N returns" (last) -> S-13 (success: parcels now status "returned to office", held by the office, awaiting the manager's decision; user and time recorded; unticked parcels stay held by the courier and are said so)   | fails: save fails -> S-13 (error: not confirmed, try again)
4. S-13 Confirm returns (success, manager only) -> tap "Decide next step" -> S-10 (filter: returned, awaiting decision) -> F-27

## F-16 Report a parcel as missing   Serves: R-050, R-051, R-052, R-060, R-087, Q-90 default
1. S-09 Parcel detail -> tap "Report missing" (1) -> S-11   | fails: courier role has no such control and a direct link leads to S-03
2. S-11 Report parcel missing -> type who last handed it over and who did not receive it, tap "Report missing" (2) -> S-09 (status "reported missing", reporter, time and both statements in history; holder stays the last confirmed one; no blame shown, default Q-90; the only way out of this status is F-25)   | fails: either statement empty -> S-11 (error); save fails -> S-11 (error: nothing lost)

## F-17 See the day's problems and open them   Serves: R-052, R-047, R-048, R-029, R-050, R-058, R-090, R-092
1. S-14 Manager home -> read the list of problem types with counts (unassigned, hub receipts not confirmed, open hub shortfalls, assigned not confirmed, reported not received by courier, conflicts, reported missing and not found, returned awaiting a decision, couriers with unsent outcomes, not moved; default Q-35) -> S-14   | fails: nothing to do -> S-14 (empty: no problems); load fails -> S-14 (error)
2. S-14 Manager home -> tap a problem type (1) -> S-15, S-12, S-16, S-17, S-19 or S-10 (the screen that fixes it; a type with 0 opens that screen's empty state)

## F-18 Decide a conflict from a late outcome   Serves: R-029, R-051, R-042, R-093
1. S-14 Manager home -> tap "Conflicts" (1) -> S-19
2. S-19 Conflicts to decide -> tap a conflict row (2), choose "Keep the current holder" or "Apply the courier's outcome" (3, default Q-46) -> S-19   | fails: save fails -> S-19 (error)
3. S-19 Conflicts to decide -> tap "Save decision" (4) -> S-19 (success: entry stays in history either way; cash due and cash collected of the entry are included, flagged "in conflict", on the S-20 row of the courier who recorded it, never the new holder's, before and after the decision, default Q-46)

## F-19 Sign in, idle warning, sign out   Serves: R-062, R-063, R-064, R-065, R-066, R-067, R-009, R-061
1. S-01 Sign-in -> enter own username and password, tap "Sign in" -> S-05 (clerk), S-14 (manager) or S-27 (courier)   | fails: wrong details -> S-01 (error); too many attempts -> S-01 (error with wait time, default Q-16); courier with no connection and no stored session -> S-01 (error: first sign-in needs a connection)
2. Any clerk or manager screen -> no input for the idle time (default Q-16: 10 minutes) -> S-02 Session warning (60 seconds before)   | fails: warning ignored -> S-01 (session ended; no parcel data; draft discarded)
3. S-02 Session warning -> tap "Stay signed in" (or any input) -> the screen the user was on
4. Any screen -> tap "Sign out" in the header (1 interaction) -> S-01 (success: signed out, screen data cleared, browser Back shows nothing)   | fails: none; for a courier with unsent outcomes the outcomes stay on the phone, not visible to another user (R-061)

## F-20 Switch language   Serves: R-069, R-070, R-071, R-072, R-074
1. Any screen -> tap the language control in the header (1) -> the same screen in the other language and direction (entered data kept)   | fails: a string is missing in the chosen language -> not allowed by R-072; unsaved input is kept (R-069)

## F-21 End a courier's session (lost phone)   Serves: R-068, R-061, R-060
1. S-16 Couriers -> tap a courier row (1) -> S-17
2. S-17 Courier's parcels -> tap "End this courier's session" (2) -> S-25   | fails: clerk -> S-03
3. S-25 End session -> tap "End session" (3) -> S-16 (success: phone signs out and clears data at its next connection; unsent outcomes handled as default Q-28)   | fails: save fails -> S-25 (error)

## F-22 Give another user the manager role for a day   Serves: R-089, R-060
1. S-14 Manager home -> tap "Cover for the manager" (1) -> S-26
2. S-26 Give manager role for a day -> choose an office user, choose the end time, tap "Give role" (2-4) -> S-26 (success: who and until when)   | fails: user from another office is not listed (R-059); save fails -> S-26 (error)
3. S-26 (success) -> tap "The day's problems" -> S-14   | fails: none (navigation only)

## F-23 See the office's monthly figures   Serves: R-054, R-040, R-088
1. S-14 Manager home -> tap "Monthly figures" (1) -> S-24 (missing and not found, reported missing and later found, hub shortfall units not received, lost total, reconciliation durations)   | fails: no data for the month -> S-24 (empty); load fails -> S-24 (error)

## F-24 Try something the role may not do   Serves: R-060, R-059, R-057
1. Any screen -> open a restricted page through an old link or bookmark -> S-03 (names the role needed; no figures or phones shown; refusal recorded)   | fails: not signed in -> S-01

## F-25 Record a missing parcel as found   Serves: R-091, R-050, R-051, R-054, R-060, R-087
1. S-14 Manager home -> tap "Reported missing" (1) -> S-10 (missing filter); a clerk uses lookup (F-02) instead   | fails: none missing -> S-10 (empty)
2. S-10 -> tap the parcel (2) -> S-09 (status "reported missing")
3. S-09 -> tap "Record found" (3) -> S-11 (found mode)   | fails: courier has no such control; a direct link -> S-03
4. S-11 -> tap the kind "Found" or "Reported in error" (4), tap the holder "This office" or "A courier" and the courier's name (5, plus 1 for a courier), type a note, tap "Save" (6) -> S-09 (this office: "received at office", assignable; courier: "assigned, not confirmed", F-07 then F-08; original report and both claims stay in history)   | fails: kind, holder or note missing -> S-11 (error beside it); save fails -> S-11 (error: nothing changed, entries kept)

## F-26 Hub shortfall: record, reopen, late arrival, count correction   Serves: R-090, R-047, R-002, R-051, R-052, R-054, R-087
1. S-12 -> "Finish batch" with fewer than the count -> S-12 (shortfall form), as F-04 step 6 -> open shortfall record
2. S-05 or S-14 -> tap "Open hub shortfalls" (1), also on a later day -> S-12 (shortfall list) -> tap the record (2) -> S-12 (shortfall record)   | fails: none open -> S-12 (shortfall list empty; closed records stay readable below); courier or another office -> S-03
3. Late parcel: S-12 (record) -> tap "Register late parcel" -> S-06 (hub mode, linked to the record) -> fields, zone, cash on delivery, "Save and print label", print -> S-07 -> tap "Back to shortfall record" -> S-12 (missing reduced by 1, original numbers kept, late parcel ID, user and time; at 0 the record reads closed)   | fails: validation, connection or save errors as F-01 -> S-06 (error, link to the record kept); print fails -> S-07 (parcel saved and marked "label not printed")
4. Wrong count: S-12 (record) -> tap "Correct the count" -> S-12 (correction form) -> type the corrected count sent and the reason, tap "Save correction" -> S-12 (new line with reason, user and time; the original count stays; no delete)   | fails: reason empty, count not a number or below the number received -> S-12 (error); save fails -> S-12 (error)

## F-27 After a failed delivery or a carry-over   Serves: R-092, R-049, R-015, R-022, R-041, R-051, R-060, R-087
1. S-14 Manager home -> tap "Returned, awaiting decision" (1) -> S-10 (filter, any day)   | fails: none -> S-10 (empty)
2. S-10 -> tap a parcel (2) -> S-09 (status "returned to office", earlier outcome shown)   | fails: clerk sees no decision control; a direct decision link -> S-03
3. New attempt: S-09 -> tap "New delivery attempt" (3) -> S-09 ("received at office") -> F-05 assigns it -> it appears on the courier's list and takes a new outcome (F-07 to F-09); history keeps every attempt   | fails: save fails -> S-09 (error: not saved)
4. Return to sender: S-09 -> tap "Return to sender" (3) -> S-09 ("to be returned to sender", held by the office, not assignable; manager can still switch to a new attempt, and after a new-attempt decision can switch back while the parcel is not yet assigned)   | fails: save fails -> S-09 (error)
5. Handover: S-09 -> an office user taps "Record handover to sender", then confirms -> S-09 ("returned to sender", holder returned, user and time)   | fails: cancelled -> nothing changes; save fails -> S-09 (error)
6. Carry-over: S-21 choice "carry over" (F-13) -> next day the parcel is on the same courier's S-27 and on S-17, marked "carried over from <date>", no new assignment; courier records an outcome (F-08, F-09) or manager reassigns (F-06)   | fails: courier list not yet loaded and no connection -> S-27 (error)

## F-28 Correct the details of a registered parcel   Serves: R-093, R-001, R-008, R-005, R-007, R-029, R-057, R-060, R-087
1. S-09 Parcel detail -> tap "Edit details" (1) -> S-06 (edit mode, filled; ID cannot change)   | fails: clerk after first assignment -> S-03 (names the manager); delivered or returned to sender -> no control for anyone
2. S-06 (edit mode) -> change the fields, tap "Save changes" (2) -> S-09 (new values; history shows old, new, user and time)   | fails: same checks as registration -> S-06 (error); parcel was assigned, delivered or changed meanwhile -> S-06 (error: not saved, says who can edit now); no connection or save fails -> S-06 (error, entries kept)
3. If a label field changed: S-09 shows "label not printed" -> tap "Print label again" (3) -> browser print dialog -> press Print (4) -> S-09 (mark gone)   | fails: print fails -> S-09 (mark stays)
4. Assigned parcel: the courier's phone receives the change at its next connection. An outcome recorded offline with the old COD amount -> S-33 (conflict in words) and S-19 (both amounts, F-18)

## Information architecture
Three role areas behind one sign-in. Each person lands on their own home (A-59). No role sees another role's area in navigation; a direct link to it ends at S-03.
```
S-01 Sign-in (all roles; language control also here)   S-04 Unsupported browser (before sign-in)
Global header on every office screen (clerk and manager): office name | lookup field + Search | language | user name | Sign out
  When the user is a manager, the manager navigation (as on S-14) also shows on the shared screens S-06, S-07, S-09, S-10, S-12, S-13
Global bar on every courier screen: Back | language | Sign out | unsent count
S-02 Session warning (overlay on any office screen)   S-03 Not available for your role

CLERK area (S-05 home)
  S-05 Clerk home -> S-06 Register parcel -> S-07 Parcel registered -> S-08 Printed label
                  -> S-12 Hub batch receipt and shortfall records (-> S-06 hub mode)
                  -> S-13 Confirm returns
  Lookup (header) -> S-09 Parcel detail | S-10 Lookup results ; S-09 -> S-11 Report missing / Record found ; S-09 -> S-06 edit mode
MANAGER area (S-14 home = day's problems)
  S-14 -> S-15 Assign parcels | S-16 Couriers -> S-17 Courier's parcels -> S-18 Reassign / S-25 End session
       -> S-19 Conflicts | S-20 Cash reconciliation -> S-21 Close the day -> S-22 Closed day -> S-23 Correction
       -> S-12 Hub batch and shortfalls | S-13 Confirm returns | S-10 filtered lists (missing, returned awaiting decision, not moved) -> S-09 | S-24 Monthly figures | S-26 Manager role for a day
  Manager also has the same header lookup and the clerk's Register and Hub batch (a manager covers a clerk; default A-58)
COURIER area (S-27 home = my parcels)
  S-27 -> S-28 Confirm handover | S-29 Parcel -> S-30 Confirm outcome and cash -> S-31 Different amount
       -> S-32 My cash | S-33 Unsent and sync problems
```
Reasons:
- Lookup lives in the header, not on a screen, so that T1 is 2 interactions from anywhere and a half-filled registration survives (P-01, R-009, D-52).
- Manager home is the day's problems list because the manager's top need after "who has what" is "see the day's problems" (U-3, R-052) and one list replaces a dashboard (D-12). Default landing is Q-55 default.
- Assign, Couriers and Cash are separate screens, not tabs on one dashboard, because each has its own primary action and its own budget (T4, T5, R-080).
- Closing the day has its own screen (S-21) because it is irreversible and has checks (unresolved parcels, unsent outcomes, returns); it also keeps S-20 to one primary action.
- Courier area is a short stack: list, parcel, confirm. Nothing deeper than three screens from the list, for one-handed use (R-032, P-03).
- Shortfall, found, decision and edit are states of S-12, S-11, S-09 and S-06, not new screens: each acts on a batch or parcel the user already has open (D-60).
- Handover and custody are visible in three places: hub receipt (S-12), courier confirm (S-28), return confirm (S-13). The holder shows in S-09 and the history there never has a delete control (R-046, R-051, P-09).
- Arabic: one set of screens, both directions, no twins (D-50). A twin set would double the screens to 66 and make the two versions drift apart; the only twin we would justify is the printed label S-08, and even that is one layout with direction chosen by the parcel's language content (default Q-11 says all screens in both languages).

## Budget vs designed interactions
Recounted in fix round 1 (R-039): T1 2, T2 6, T3 3, T4 5, T5 3. Counted on this design on paper, not measured on a mockup. Sender suggestions (D-57) add nothing when typed through or accepted by keyboard (A-62); clicking one would add 1 and break T2 and the hub per-parcel count.
| Flow | Task | Budget (source) | Designed | Spare | Notes |
|---|---|---|---|---|---|
| F-02 | T1 open a parcel by ID from any clerk screen | 2 plus typing (R-010) | 2 | 0 | click field, press Search; result visible at once |
| F-01 | T2 register walk-in parcel and print label | 6 plus typing (R-003) | 6 | 0 | Register, origin, zone, COD, Save and print, browser Print. The zero spare is a risk: if the print dialog counts differently, or the client wants a required extra field, T2 fails. Preselecting walk-in would save 1 but R-002 says origin is a required choice |
| F-08 | T3 delivered COD expected amount | 4 taps (R-023) | 3 | 1 | row, Delivered, Collected exactly; a different amount takes 5 (outside T3) |
| F-05 | T4 assign 3 parcels to one courier | 6 (R-015) | 5 | 1 | 3 ticks, courier, Assign |
| F-13 | T5 close the day after 3 hand-ins | 5 beyond typing (R-039) | 3 with one hand-in difference and reason; 2 with none (a doorstep difference adds 0) | 2 | unsent outcomes add 1; each unresolved parcel adds 1; with a difference plus 2 of those the budget is exactly used |
| F-03 | find by phone or sender (R-012) | 4 plus typing | 3 | 1 | click field, Search, tap row |
| F-04 | next hub parcel after the first (R-002, default Q-34) | 3 plus typing | 3 | 0 | zone, COD, Save and register next |
| F-19 | sign out (R-065) | 1 | 1 | 0 | header control on every screen |
| F-20 | switch language (R-069) | none stated | 1 | n/a | header control |
| F-05 | reach "unassigned count" (R-015) | visible before selecting | 0 | n/a | shown on S-15 on arrival |
Not budgeted by a requirement: F-25 record found 6 (7 to a courier), F-27 decision 3 from S-14 per parcel, F-28 edit 2 (4 with reprint), F-05 at volume (S-15 variant V120): a whole zone 4 (zone, select all shown, courier, Assign); T4 itself, 3 chosen parcels among 120, is 5 without the zone filter and 6 with it (zone, 3 ticks, courier, Assign), so zero spare, scrolling not counted; F-13 with the 8-courier sample (S-20 variant V8) 4 beyond typing (2 reasons, check, close). F-06 reassign 5, F-07 morning confirm 2 plus ticks, F-11 correction 4, F-12 cash check 1, F-15 return confirm 2 plus ticks, F-16 report missing 2, F-18 decide conflict 4. R-040 (under 30 minutes for 8 couriers) is a time target, not a count; the designed count for 8 couriers is 8 typed amounts, 1 reason click per difference, 2 closing interactions. The time itself is not measured here.
