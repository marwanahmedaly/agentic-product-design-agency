# Requirements
Owner: requirements-analyst. Date: 2026-12-04. TRIAL 2, SIMULATED client (Nile Express, Hala Mansour). Fix round 1 (after 09_critique.md: C-20, C-21, C-23, C-24, C-27, C-30, C-39, R-032 target size). No client answered: every default used in this round is an assumption marked "needs client decision (simulated trial)".
Inputs used: 01_brief.md, 01_decision_log.md (D-01..D-14), 01_assumptions.md (A-01..A-18), 02_patterns/ (9 cards, used only to frame questions, never as a source), 02_sources.md (Q-40..Q-44, A-50..A-54), 02_critique.md, 09_critique.md, 00_strategy.md (task budgets T1..T5, lead instruction).
Source labels: `client said` = D-xx or brief line; `lead` = lead's instruction or 00_strategy.md (budget numbers); `proposed` = my default, only ever in the ambiguity log and referenced by Q-xx.

## Scope summary (3 lines) and Out of scope
1. Five jobs (D-03): clerk registers a parcel and prints a label; manager assigns parcels to couriers; courier records outcome and COD on a phone, tolerating hours offline (D-08); end-of-day cash reconciliation; "where is parcel X" lookup in under 10 seconds.
2. Cross-cutting: handover and custody (the client's core pain, brief purpose and D-04), role-based privacy (D-10), Arabic and English with RTL (D-09), accessibility, session security, SMS status notifications (D-05).
3. Arabic scope: **Arabic and English on every screen, message and printed label of the clerk, manager and courier roles** (default from A-07, which treats both languages as required for all roles). The brief does not say whether every role needs both languages, so this is a **client decision, Q-11**. Finance screens do not exist in this slice. The count of screens affected is for UX and design-qa to state; I do not design screens.

Out of scope (brief non-goals D-07 plus lead list):
- Head-office finance cross-office view and office payout (U-4 is not served in this slice).
- SMS configuration (provider choice, templates editor, schedules). SMS sending of status events stays in scope (R-055, R-056).
- Route planning suggestions (D-06 nice-to-have). Customer self-service tracking page (D-06, D-01).
- Pricing configuration (D-13). Default for this slice: weight bands and three zones as a read-only price table (Q-10).
- Accounting or general ledger, payroll, fleet maintenance, customer accounts or invoicing portal (D-07).

## Requirements

### Cash terms (used by R-016, R-024, R-029, R-034 to R-038, R-042, R-043)
These name distinct quantities; final user-facing wording belongs to the content deck, which must keep one distinct term per quantity.
- COD value held: the sum of the COD amounts of all parcels a courier currently holds, whatever their outcome. It is not cash the manager should expect to receive.
- Cash due: the sum of the COD amounts (per parcel: the "expected amount") of the parcels the courier recorded as delivered.
- Cash collected: the sum of the amounts the courier recorded as collected on those deliveries.
- Doorstep difference: collected minus due, per parcel; short when negative, over when positive; carries the courier's reason.
- Handed in: the amount the manager enters as received from the courier.
- Hand-in difference: handed in minus cash collected; short or over; carries the manager's reason.
The two kinds of difference, and short and over amounts, are never netted against each other (A-34).

### Job 1: Register a parcel and print a label

### R-001 Register a parcel with required data
Statement: A clerk can register a parcel by entering sender, recipient name, recipient phone, delivery address, zone, weight, and cash-on-delivery (yes or no, with amount if yes), and the system gives it a parcel ID that is unique across all 14 offices.
Source: D-03 job 1, D-05, U-1
Priority: must
Acceptance:
- [ ] Saving with any required field empty is refused and the message names each missing field.
- [ ] After saving, the parcel ID is visible at once and a second parcel registered at a different office at the same time gets a different ID (test with 2 offices, 20 parcels each: 0 duplicate IDs).
- [ ] A parcel marked COD cannot be saved without an amount greater than 0; a parcel not marked COD has no amount field value saved.
Blocks on: Q-14 (ID source), Q-33 (phone format).

### R-002 Register a parcel that came from the hub
Statement: A clerk can register a parcel received from the central hub through the same registration data as a walk-in, and the parcel records its origin as walk-in or hub.
Source: D-03 job 1 ("walk-in or from the hub"), A-08
Priority: must
Acceptance:
- [ ] Origin is a required value with exactly two options (walk-in, hub); a parcel cannot be saved without it.
- [ ] Origin is shown in the parcel's history and in lookup results for that parcel.
- [ ] Registering 10 hub parcels in a row takes no more interactions per parcel than the target in Q-34 (count by design-qa).
Blocks on: Q-34, Q-23.

### R-003 Registration and label task budget (T2)
Statement: From a signed-in clerk home, a clerk can register one walk-in parcel and print its label in at most 6 interactions plus typing.
Source: lead (00_strategy.md T2), D-03 job 1, D-12 ("fast")
Priority: must
Acceptance:
- [ ] Counted from a fresh start using visible controls only (each tap, click or screen change counts, typing does not): actual is 6 or fewer.
- [ ] The count includes choosing walk-in origin, entering COD, and the print action; none is hidden behind a setting.

### R-004 Label content
Statement: The printed label shall carry the parcel ID in human-readable and machine-readable form (same value), recipient name, delivery address, zone, destination office, COD amount for COD parcels, and shall not carry the recipient phone number.
Source: D-03 job 1, D-10 (label travels with the parcel through many hands)
Priority: must
Acceptance:
- [ ] Reading the machine-readable code with a scanner gives exactly the printed ID for 10 of 10 test labels.
- [ ] A COD label shows the amount; a non-COD label shows no amount or a clear "no cash" marker.
- [ ] No label for any test parcel shows the recipient phone in any form.
- [ ] Label prints from the browser with no installed software (D-11).
Blocks on: Q-43 (label size, printer, sample label), Q-14, Q-15.

### R-005 Label print failure
Statement: When printing fails or no printer is available, the system shall keep the parcel registered, say that the label has not been printed, and let the clerk retry without re-entering data.
Source: D-03 job 1, D-12 ("trustworthy")
Priority: must
Acceptance:
- [ ] With the printer switched off, the parcel exists in lookup afterwards and the clerk sees the words "label not printed" (or equivalent) for it.
- [ ] A retry action prints the label with 0 fields re-typed.
- [ ] The parcel keeps the "label not printed" mark until a print succeeds, then the mark disappears.

### R-006 Arabic text prints correctly on the label
Statement: Arabic recipient names and addresses shall print on the label with letters joined and in correct reading order.
Source: D-09, A-04
Priority: should
Acceptance:
- [ ] A label with a 40-character Arabic address, printed on the client's printer, reads correctly to a native reader (provisional until a native speaker reviews).
- [ ] A line mixing Arabic words and a Latin building code or number keeps the code and number in readable order.
Blocks on: Q-43, Q-29.

### R-007 Price shown from a read-only table
Statement: The system shall show the parcel's price at registration, taken from a read-only table of weight bands and three zones, and no role can edit the table in this release.
Source: D-13 (simple branch only), brief context ("senders pay per parcel")
Priority: should
Acceptance:
- [ ] For a weight exactly on each band boundary and for each of the 3 zones, the shown price equals the table value (test all boundaries).
- [ ] No role has a control to change the table, a discount, a surcharge or a COD fee.
Blocks on: Q-10 (D-13 unresolved), Q-30 (when the sender pays), A-09 (zone list).

### R-008 Phone number check at registration
Statement: The system shall refuse a recipient phone number that does not match the agreed format and say what is wrong.
Source: D-03 job 1, D-05 (SMS needs a working number), U-1 (interrupted, low-to-medium skill)
Priority: should
Acceptance:
- [ ] A number with a wrong digit count is refused with a message beside the field in the chosen language.
- [ ] A valid number typed with spaces or a leading + is accepted and stored in one form.
Blocks on: Q-33.

### R-009 Interrupted registration
Statement: When a clerk leaves an unsaved registration to use lookup, the entered data shall still be there on return, and it shall be discarded if the session ends.
Source: U-1 ("often interrupted"), D-10, D-11
Priority: should
Acceptance:
- [ ] Fill 4 fields, open lookup, return: the 4 fields still hold their values.
- [ ] After sign-out or idle timeout, a different user signing in on the same PC sees an empty registration.

### Job 5: Answer "where is parcel X?"

### R-010 Lookup by parcel ID shows status and holder (T1)
Statement: A clerk can open a parcel by typing its ID into lookup from any clerk screen, with at most 2 interactions plus typing, and the parcel's current status, current holder, office and time of last update are visible with no further click.
Source: D-03 job 5, lead (00_strategy.md T1), U-1
Priority: must
Acceptance:
- [ ] From 5 different clerk screens, interactions to reach the result are 2 or fewer (typing not counted).
- [ ] The result shows status word, holder (hub, an office, a named courier, delivered, returned), and last update time without scrolling at 1366x768.
- [ ] Opening the result needs no second confirmation or tab change.

### R-011 Lookup time
Statement: A trained clerk shall be able to answer "where is parcel X" in under 10 seconds from the moment the clerk starts, and the system shall show the result within the response time in R-083.
Source: D-03 job 5 (client said: "under 10 seconds")
Priority: must
Acceptance:
- [ ] Stopwatch from first click to status visible, 10 trials by 2 different testers with a 10-character ID: all 10 under 10 seconds.
- [ ] Time from pressing search to result shown is within R-083 on the oldest office PC.

### R-012 Lookup without the parcel ID
Statement: A clerk can find a parcel by the recipient's phone number or the sender's name when the caller has no ID, and when several parcels match the results show enough to tell them apart (parcel ID, recipient name, date, status).
Source: U-1 (answers "where is my parcel" calls), D-03 job 5, A-50
Priority: should
Acceptance:
- [ ] Searching a full phone number with 3 parcels on it returns all 3, newest first, each showing the four fields.
- [ ] Searching a sender name returns only parcels visible to the clerk's office under the rule in R-059/Q-26.
- [ ] A clerk answering a caller with only a phone number reaches a status in 4 or fewer interactions plus typing.
Blocks on: Q-44, Q-26.

### R-013 Lookup finds nothing
Statement: When lookup finds no parcel, the system shall say so using the value typed, keep that value editable, and tell the clerk what to check.
Source: D-03 job 5, U-1
Priority: must
Acceptance:
- [ ] Typing a non-existent ID shows a message that contains the typed value and says no parcel was found; the field is not cleared.
- [ ] The message offers at least one next step (check digits, search by phone or sender) in words.
- [ ] A parcel that exists but belongs to another office is described according to Q-26, not as non-existent unless Q-26 says so.
Blocks on: Q-26.

### R-014 Lookup when the connection or server fails
Statement: When the office PC cannot reach the system, the lookup and registration functions shall say in plain words that there is no connection, keep what was typed, and allow retry.
Source: D-12, D-03 job 5; office offline is not required (D-08 covers couriers only, Q-13)
Priority: should
Acceptance:
- [ ] With the network cable removed, a lookup shows a "no connection" message within 10 seconds and keeps the typed ID.
- [ ] After reconnecting, one retry action returns the result without retyping.
- [ ] The message does not say "not found" while the cause is the connection.

### Job 2: Assign parcels to couriers

### R-015 Assign several parcels to one courier (T4)
Statement: A manager can select several unassigned parcels of the office and assign them to one courier, and 3 parcels can be assigned in at most 6 interactions.
Source: D-03 job 2, lead (00_strategy.md T4), U-3
Priority: must
Acceptance:
- [ ] Counted from the assign screen start: assigning 3 parcels to one courier takes 6 or fewer interactions.
- [ ] After assigning, the 3 parcels show that courier as holder in lookup (R-010) within 5 seconds.
- [ ] The manager can see the count of unassigned parcels before selecting.

### R-016 Know who has what
Statement: The manager shall see, for each courier of the office, the number of parcels held and the COD value held (see Cash terms) for those parcels, under a name different from cash due and cash collected.
Source: D-03 job 2 ("know who has what"), U-3, D-12
Priority: must
Acceptance:
- [ ] Test data of 3 couriers with 12, 8 and 0 parcels shows those counts and COD value held totals that equal the sum of the parcels' COD amounts.
- [ ] A courier holding only parcels with outcome absent or refused (test total 470) shows 470 only as COD value held; neither the figure nor its name says "expected", "due" or "to collect", in either language.
- [ ] No two of COD value held, cash due and cash collected share a name on any manager or courier screen.
- [ ] A courier with 0 parcels is listed with 0, not omitted.
- [ ] After a reassignment (R-018) both couriers' figures update within 5 seconds.

### R-017 Only received parcels can be assigned
Statement: The system shall refuse to assign a parcel that the office has not confirmed as received, and say why.
Source: brief purpose and D-04 (parcels lost in handover), D-03 job 2
Priority: must
Acceptance:
- [ ] A parcel record not confirmed as received (possible only if parcel IDs are known before receipt, Q-23) does not appear in the assignable set, or selecting it gives a message naming the reason; a missing unit in a hub shortfall record (R-090) is never assignable.
- [ ] After receipt is confirmed (R-047) the same parcel can be assigned.
Blocks on: Q-23.

### R-018 Reassign a parcel
Statement: A manager can move a parcel from one courier to another before an outcome is recorded, and the history records both couriers, the time and the manager.
Source: D-03 job 2, brief purpose (custody)
Priority: must
Acceptance:
- [ ] After reassignment the first courier's list no longer contains the parcel once that phone is online, and the second courier's list contains it.
- [ ] The history shows one entry with from, to, time and user.
- [ ] A parcel with a recorded outcome cannot be reassigned without the action being logged as a correction (R-031); assigning a new attempt after a re-attempt decision (R-092) is not a correction.

### R-019 Assign screen empty states
Statement: The system shall tell the manager in words when there are no unassigned parcels, and when the office has no courier available to assign to.
Source: D-03 job 2, U-3
Priority: should
Acceptance:
- [ ] With 0 unassigned parcels the manager sees a message saying so, not a blank area.
- [ ] With 0 active couriers the manager sees a message saying so and what to do (ask for a courier account, Q-16).
Blocks on: Q-16.

### R-020 Courier workload notice
Statement: The system shall tell the manager when a courier has been given more parcels in a day than the usual range.
Source: U-2 (25 to 40 parcels a day)
Priority: could
Acceptance:
- [ ] Assigning one parcel above the limit in Q-38 shows a notice; assigning parcels at or below the limit does not.
- [ ] The notice does not stop the manager from assigning.
Blocks on: Q-38.

### Job 3: Courier records outcome and COD

### R-021 Courier sees own list
Statement: A courier can see the list of parcels assigned to them, and only those, with ID, recipient name, address and expected COD amount.
Source: D-03 job 3, D-05, U-2, D-10
Priority: must
Acceptance:
- [ ] Courier A sees exactly the parcels assigned to A in test data (12 of 12, 0 of B's).
- [ ] Each row shows the four fields; recipient phone follows R-057.

### R-022 Record an outcome
Statement: A courier can record one outcome for a parcel: delivered, recipient absent, refused, or wrong address (plus any extra reasons from Q-40), and the system stores outcome, time and courier.
Source: D-03 job 3, D-05, U-2
Priority: must
Acceptance:
- [ ] The four named outcomes are available; saving with none chosen is refused.
- [ ] A saved outcome appears in lookup with the outcome word, time and courier name.
- [ ] A parcel cannot hold two outcomes within one delivery attempt; a second entry is handled as a correction (R-031). A new attempt (R-092) takes its own outcome and the earlier one stays in history.
Blocks on: Q-40, Q-20.

### R-023 Courier task budget (T3)
Statement: A courier can record "delivered, cash on delivery, expected amount" for one parcel from the list in at most 4 taps.
Source: lead (00_strategy.md T3), D-03 job 3, D-12 ("big buttons")
Priority: must
Acceptance:
- [ ] Counted from the list: taps to saved are 4 or fewer, with no typing when the collected amount equals the expected amount.
- [ ] The amount that will be recorded is visible before the final tap.
Blocks on: Q-19 (whether the expected amount is pre-filled or must be confirmed), Q-42.

### R-024 COD amount rules
Statement: When a courier records a COD parcel as delivered, the system shall require the amount collected; if it differs from the expected amount, it shall show the difference and require a reason.
Source: D-03 jobs 3 and 4, D-05
Priority: must
Acceptance:
- [ ] Expected 250, collected 200: the difference of 50 short is shown and saving without a reason is refused.
- [ ] A non-COD parcel marked delivered asks for no amount.
- [ ] A COD parcel marked absent, refused or wrong address records 0 collected and saves without an amount entry.
- [ ] The history of a parcel with due 250 and collected 200 shows, to the manager, due 250, collected 200, 50 short, the courier's reason (including any typed note), courier and time.
Blocks on: Q-19, Q-22.

### R-025 Courier list and entry work offline
Statement: The courier's list and outcome entry shall work with no internet connection for at least the offline period in Q-13, and everything recorded shall stay on the phone.
Source: D-08, A-14, U-2
Priority: must
Acceptance:
- [ ] With the phone in airplane mode, the courier opens the list and records 10 outcomes (3 COD); all 10 show on the phone.
- [ ] After the offline period in Q-13 has passed on the test clock, with the phone still offline, the 10 outcomes are still there and still editable.
- [ ] Closing and reopening the app or browser while offline loses none of the 10.
Blocks on: Q-13, Q-18, Q-39.

### R-026 Courier list is available before going offline
Statement: The courier's parcel list for the day shall be stored on the phone whenever the phone is online, and if it has never been loaded the courier is told that the list needs a connection.
Source: D-08, U-2
Priority: must
Acceptance:
- [ ] After one online load, going offline leaves the full list (ID, name, address, expected COD) available.
- [ ] On a phone with no stored list and no connection, a message states that the list could not be loaded and needs a connection; it does not show an empty list as if there were no parcels.
- [ ] A parcel assigned after the last online load is not shown, and the screen states when the list was last updated.

### R-027 Automatic sync without duplicates or loss
Statement: When the connection returns, the phone shall send saved outcomes to the system without any action by the courier, in the order recorded, with none lost and none duplicated.
Source: D-08, brief purpose
Priority: must
Acceptance:
- [ ] 20 outcomes recorded offline all appear on the manager side within the time in Q-13 of the connection returning; manager count equals 20.
- [ ] Cutting the connection halfway through sending, then restoring it, gives exactly 20 outcomes on the manager side (not 19, not 21).
- [ ] SMS notifications (R-055) are sent once per outcome, not once per send attempt.
Blocks on: Q-13.

### R-028 Unsent outcomes are marked
Statement: The courier shall see, in words, which outcomes have not yet reached the system and how many are unsent, and the marks shall clear when sync completes.
Source: D-08, D-12 ("trustworthy"); gap named in 02_patterns P-04
Priority: must
Acceptance:
- [ ] Offline: each recorded outcome shows "not sent" (or equivalent word, not colour alone) and a count of unsent outcomes appears on the list.
- [ ] After sync completes, the count reads 0 and the marks are gone.
- [ ] If sync fails, the courier sees a message that the data is safe on the phone and that sending will retry.

### R-029 Conflict at sync
Statement: When an outcome arrives for a parcel that was reassigned or already closed while the phone was offline, the system shall keep the outcome in the history, flag the conflict to the courier and the manager, and not silently overwrite or drop it.
Source: D-08, brief purpose and D-04 (custody)
Priority: must
Acceptance:
- [ ] Reassign parcel P from courier A to B while A's phone is offline; A then records "delivered" for P and syncs: the manager sees a conflict flag on P; A's entry exists in P's history.
- [ ] A is told in words that P was reassigned and the entry needs the manager's decision.
- [ ] The cash due and cash collected in that entry are included in the reconciliation row of courier A, who recorded it, and not in courier B's, flagged as in conflict (R-035).

### R-030 Outcome records the time on the phone
Statement: Each outcome shall store the time it was entered on the phone, and show it with a "recorded offline" mark when it was sent later.
Source: D-08, D-03 job 4
Priority: must
Acceptance:
- [ ] Outcome entered at 10:00 offline and synced at 13:00 shows 10:00 as its time and the offline mark on the manager side.
- [ ] Outcome entered online shows no offline mark.

### R-031 Correct a wrong outcome
Statement: A courier can correct an outcome entered by mistake until the day is closed (Q-21), and the original entry remains in the history.
Source: D-03 job 3, U-2, D-12
Priority: should
Acceptance:
- [ ] After correction, the parcel shows the new outcome and the history shows both entries with times.
- [ ] After the manager closes the day, the courier cannot correct; the manager can only through R-043.
Blocks on: Q-21.

### R-032 Courier flow usable on a small phone
Statement: All courier functions shall be usable on a 360 CSS pixel wide screen with one hand, with every tap target at least the courier target size in Q-17 and no horizontal scrolling.
Source: D-12 ("clear, big buttons"), U-2, lead (00_strategy.md principle 3)
Priority: must
Acceptance:
- [ ] At 360 px width, no courier screen scrolls sideways.
- [ ] The measured hit area of every tappable control on every courier screen, including header, language, back, link and choice controls, is 48 by 48 CSS px or more (Q-17 proposed value, A-42). A smaller general component minimum (for example 44 px) does not satisfy this on courier screens.
- [ ] Text on courier screens is 16 CSS px or larger (R-078).
Blocks on: Q-17.

### R-033 Courier empty state and progress
Statement: The courier shall see a message when no parcels are assigned, and otherwise a count of done and remaining parcels.
Source: D-03 job 3, U-2 (25 to 40 parcels a day)
Priority: should
Acceptance:
- [ ] With 0 parcels the courier sees a message saying nothing is assigned yet and when the list was last updated.
- [ ] With 30 parcels, 12 done, the screen shows 12 done and 18 remaining.

### R-034 Courier sees cash to hand in
Statement: The courier shall see their cash collected (see Cash terms) so far, so they know the amount to hand in.
Source: D-03 jobs 3 and 4
Priority: should
Acceptance:
- [ ] Three COD deliveries of 100, 250 and 75 show a total of 425 on the courier's phone, offline and online.
- [ ] Unsent outcomes are included and marked as unsent.

### Job 4: End-of-day cash reconciliation

### R-035 Reconciliation per courier
Statement: The manager shall see, for each courier, cash due, cash collected, the doorstep difference with the parcel and the courier's reason behind it, the amount handed in as entered by the manager, and the hand-in difference (see Cash terms).
Source: D-03 job 4, D-05, U-3, D-12
Priority: must
Acceptance:
- [ ] Test data 100 + 250 + 75 due and collected gives due 425, collected 425; entering handed in 400 shows hand-in difference 25 short.
- [ ] Test data due 250, collected 200, handed in 200: the courier row shows 50 short at the door, the parcel ID and the courier's reason (including any typed note), although the hand-in difference is 0.
- [ ] Two parcels, one 50 short and one 50 over at the door, show both amounts; the row does not read as no difference.
- [ ] All figures are shown for each courier of the office on one view, with no export step.
- [ ] A courier with cash due 0 and cash collected 0 shows both as 0 and needs no hand-in entry; a courier with due above 0 and collected 0 still needs a hand-in entry.
Blocks on: Q-42, Q-22, Q-19, Q-41.

### R-036 Reconciliation per office
Statement: The manager shall see the office totals of cash due, cash collected, handed in, and both kinds of difference across all couriers, with short and over totalled separately.
Source: D-03 job 4, D-12
Priority: must
Acceptance:
- [ ] In test data of 3 couriers, the office totals of due, collected and handed in, and the short and over totals of each difference kind, equal the sums of the courier rows.
- [ ] The total changes when a hand-in amount is changed, within 2 seconds.

### R-037 Discrepancies are highlighted
Statement: Any non-zero doorstep difference or hand-in difference shall be highlighted with words that say short or over and which of the two kinds it is, in the courier row, the close check, the closed day record and the parcel history (doorstep only); a courier row with both kinds at zero shall not be highlighted.
Source: D-03 job 4, D-12 (differences always visible)
Priority: must
Acceptance:
- [ ] A courier row with hand-in difference -25 shows the word "short" (or equivalent) and the amount, readable in a greyscale view.
- [ ] Due 250, collected 200, handed in 200: the courier row, close check, closed day record and parcel history each show 50 short at the door and the courier's reason.
- [ ] A row with both kinds of difference at 0 carries no highlight.
- [ ] A difference of any size above 0, of either kind, is highlighted (no tolerance) unless Q-21 sets one.
Blocks on: Q-21.

### R-038 Closing with a difference needs a reason
Statement: The manager can close the day only after every courier row that needs one (R-035) has a hand-in entry and every non-zero hand-in difference has a manager's reason; before closing is confirmed, every doorstep difference is shown with the courier's reason, and all differences stay on the record after closing.
Source: D-03 job 4, D-12 (differences never hidden)
Priority: must
Acceptance:
- [ ] Attempting to close with one required courier row blank is refused, naming the courier.
- [ ] Attempting to close with a hand-in difference and no reason is refused, naming the courier.
- [ ] Due 250, collected 200, handed in 200: before closing is confirmed the manager sees courier, parcel ID, 50 short at the door and the courier's reason; no extra manager reason is required for it (A-35).
- [ ] After closing, both kinds of difference and their reasons are still visible when the day is opened again.
Blocks on: Q-21, Q-41.

### R-039 Close-day task budget (T5)
Statement: After all 3 couriers have handed in cash, the manager can close the day in at most 5 interactions beyond typing hand-in amounts.
Source: lead (00_strategy.md T5), D-03 job 4
Priority: must
Acceptance:
- [ ] Counted from the cash screen start: 5 or fewer interactions beyond typing.
- [ ] The count holds with one courier having a difference and a reason entered.

### R-040 Evening reconciliation under 30 minutes
Statement: An office of 8 couriers, each with 25 to 40 parcels and 60 percent COD, shall be reconcilable and closed in under 30 minutes, and the system shall record the start and close time of each reconciliation.
Source: D-04, brief context (2 hours today)
Priority: must
Acceptance:
- [ ] Simulated walkthrough on the prototype with 8 couriers: counted time from opening reconciliation to closing is under 30 minutes (simulated, not user testing).
- [ ] In a live pilot, the median recorded time from start to close over 10 working days is under 30 minutes.
- [ ] Start and close times are stored for every closed day and visible to the manager.
Blocks on: Q-37 (baseline).

### R-041 Unresolved parcels at close
Statement: At closing, the manager shall see every parcel still held by a courier without an outcome, and each one shall be handled (returned to office, or carried over under Q-21) before the day can close.
Source: brief purpose and D-04 (lost in handover), D-03 job 4
Priority: must
Acceptance:
- [ ] A courier holding 3 parcels with no outcome shows those 3 IDs in the closing view; closing is refused until each has a handling choice.
- [ ] A parcel carried over remains on that courier's record the next day, appears in that courier's next-morning list and in the manager's view of that courier's parcels, marked as carried over with the original date (R-092).
- [ ] A parcel returned to office is held by the office only after R-049 confirmation.
Blocks on: Q-21, Q-20.

### R-042 Unsent outcomes at reconciliation
Statement: The system shall show the manager when a courier has outcomes not yet sent, and shall not treat that courier's cash due and cash collected as final until they are sent or the manager records a decision.
Source: D-08, D-03 job 4
Priority: must
Acceptance:
- [ ] A courier phone with 4 unsent outcomes shows that courier's row marked "4 outcomes not yet received", and the cash due and cash collected figures are labelled provisional.
- [ ] Closing with such a row requires the manager to enter a reason; this is stored with the closing.
- [ ] When the outcomes arrive after closing, the day is flagged as changed after close (R-043).

### R-043 Closed day is locked
Statement: After closing, figures cannot be edited; the manager can add a correction with a reason, and the original figures and every correction stay in the history.
Source: D-03 job 4, D-12 ("trustworthy"), brief purpose
Priority: must
Acceptance:
- [ ] After closing there is no control that changes a hand-in amount; the correction control requires a reason.
- [ ] The history of a corrected day lists the original figure, new figure, reason, user and time.
- [ ] The closed day record shows per courier cash due, cash collected, each doorstep difference with parcel ID and courier reason, handed in, hand-in difference and manager reason.
Blocks on: Q-21.

### R-044 Money display
Statement: All cash amounts shall show in the agreed currency with a consistent number of decimals, and shortfalls and overs shall be unambiguous.
Source: D-03 job 4, D-09
Priority: should
Acceptance:
- [ ] Every amount on every in-scope screen and label uses the same currency and decimals (Q-22).
- [ ] A shortfall is distinguishable from an over by word, not only by a minus sign or colour.
Blocks on: Q-22, Q-29.

### R-045 Reconciliation empty states
Statement: The system shall say in words when there is nothing to reconcile (no COD parcels delivered that day, or no couriers with parcels).
Source: D-03 job 4
Priority: should
Acceptance:
- [ ] A day with 0 COD deliveries shows a message that no cash is due and still allows closing.
- [ ] A day with 0 parcels shows a message saying so.

### Cross-cutting: Handover and custody (client's core pain)

### R-046 Every parcel has exactly one holder
Statement: At any time every parcel record shall have exactly one recorded holder: hub, a named office, a named courier, returned (to sender, R-092), or delivered. Units missing from a hub batch with no known ID are not parcel records and are held in a shortfall record (R-090).
Source: brief purpose, D-04, D-03 job 5
Priority: must
Acceptance:
- [ ] In a test set of 100 parcels moved through all stages, each parcel shows one holder after every step (0 with none, 0 with two).
- [ ] Lookup (R-010) displays the holder for every test parcel.
Blocks on: Q-90.

### R-047 Hub receipt is confirmed per parcel
Statement: When a batch arrives from the hub, the office shall confirm receipt parcel by parcel, compare with the count the hub says it sent, and show what was not received: by parcel ID where IDs are known in advance, otherwise as a count in a shortfall record (R-090).
Source: brief purpose, D-04 (core pain), A-08
Priority: must
Acceptance:
- [ ] A batch of 20 with 18 confirmed shows "18 of 20 received" and 2 missing; under the Q-23 default no parcel ID is shown or invented for the 2.
- [ ] Nothing not confirmed can be assigned (R-017): missing units stay in the shortfall record; where IDs are known in advance, those parcels stay "not received".
- [ ] The confirmation records who confirmed and when.
Blocks on: Q-23, Q-90, Q-14.

### R-048 Handover from office to courier is confirmed
Statement: Each assignment shall be confirmed by the courier as received, and the manager shall see assigned parcels not yet confirmed.
Source: brief purpose, D-04, D-03 job 2
Priority: must
Acceptance:
- [ ] After assignment, parcels show "assigned, not confirmed" until the courier confirms; the manager sees the count by courier.
- [ ] A courier can confirm while offline (R-025) and the confirmation syncs (R-027).
- [ ] The history records assigned time and confirmed time.
Blocks on: Q-24.

### R-049 Return from courier to office is confirmed
Statement: A parcel the courier brings back shall remain recorded as held by the courier until an office user confirms receipt, and then be recorded as held by the office.
Source: brief purpose, D-04, D-03 job 3 and 4
Priority: must
Acceptance:
- [ ] A parcel marked absent stays "held by courier X" until an office user confirms it back; the confirmation records user and time.
- [ ] At closing (R-041) unconfirmed returns are listed.

### R-050 Report a parcel as missing
Statement: A clerk or manager can mark a parcel as reported missing with the claim of who last handed it over and who did not receive it, and the system shall record both statements, who reported, and when, without assigning blame automatically.
Source: brief purpose, D-04
Priority: must
Acceptance:
- [ ] A parcel reported missing shows the status word for missing, the reporter and time, and both claims in its history.
- [ ] A missing parcel appears in the manager's list of problems (R-052).
- [ ] Accountability wording shown to users follows Q-90, not a default built in by the system.
- [ ] A parcel reported missing keeps one recorded holder (the last confirmed one) and can leave the missing status only through a "found" entry (R-091).
Blocks on: Q-90.

### R-051 History cannot be deleted or silently changed
Statement: Status and custody history shall have no delete function for any role, and any correction shall be a new entry that keeps the old one.
Source: brief purpose, D-04, D-12 ("trustworthy")
Priority: must
Acceptance:
- [ ] No role has a control that deletes a history entry or edits its time or user.
- [ ] A corrected status shows 2 entries (old, new) with user and time.

### R-052 Manager sees the day's problems
Statement: The manager shall see one list of the office's problems that need action: unassigned parcels, unconfirmed hub receipts, open hub shortfalls (R-090), assigned not confirmed, conflicts, parcels reported missing and not found, returned parcels awaiting a decision (R-092), couriers with unsent outcomes, and parcels not moved for the time in Q-35.
Source: U-3 ("see the day's problems"), D-04, D-12 (no busy dashboards)
Priority: should
Acceptance:
- [ ] Each problem type from the list appears with a count and opens the affected parcels; a day with none shows a "no problems" message.
- [ ] The list contains no chart (D-12).
Blocks on: Q-35.

### R-053 Status vocabulary
Statement: The system shall use one defined set of tracking statuses, each with a single plain word in Arabic and English, and every status shall appear with its word wherever it is shown.
Source: D-05 (tracking statuses), D-12
Priority: must
Acceptance:
- [ ] The status list in the data and the statuses shown on every screen match 1 to 1 (no unlisted status appears).
- [ ] Each status has an Arabic and an English word.
- [ ] The set covers at least: registered, received at office, assigned, delivered, recipient absent, refused, wrong address, returned to office, to be returned to sender, returned to sender, reported missing.
Blocks on: Q-40, Q-20.

### R-054 Success-measure data
Statement: The system shall allow counting, per office and per month, parcels reported missing and not found, parcels reported missing and later found, and hub shortfall units still not received, and shall store reconciliation durations (R-040).
Source: D-04 (lost parcels halved in 6 months)
Priority: should
Acceptance:
- [ ] For a chosen office and month, each of the three counts equals the test data count, and the lost total equals "missing and not found" plus "shortfall units not received" (A-37, A-40).
- [ ] The count is available to the office manager for own office.
Blocks on: Q-37.

### Cross-cutting: SMS notifications (D-05, D-01)

### R-055 SMS on status events
Statement: The system shall send an SMS to the recipient phone on each status event in the agreed set, and record for each SMS the time and the result (queued, sent, failed).
Source: D-05, D-01
Priority: must
Acceptance:
- [ ] Moving a test parcel through each status in Q-12 produces one SMS record per event, shown in the parcel history with time and result.
- [ ] No SMS is sent for statuses outside the set in Q-12.
- [ ] The SMS carries the parcel ID and status in the language chosen by Q-12/A-18, and no other personal data of sender or other recipients.
Blocks on: Q-12, A-03.

### R-056 SMS failure does not block work
Statement: A failed SMS shall not stop a status or outcome from being saved, and the failure shall be visible to the clerk and manager.
Source: D-05, D-08
Priority: must
Acceptance:
- [ ] With the SMS service disabled, a courier outcome saves and syncs; the history shows the SMS as failed.
- [ ] The parcel's lookup view shows that a notification failed.

### Cross-cutting: Role-based privacy and permissions (D-10)

### R-057 Who may see the recipient phone number
Statement: Recipient phone numbers shall be visible only to the roles in the agreed role matrix; by default a courier sees a phone number only for parcels currently assigned to them.
Source: D-10, A-15
Priority: must
Acceptance:
- [ ] Signed in as each role (clerk, manager, courier), the phone is visible exactly where Q-15 says and nowhere else (checked on every in-scope screen).
- [ ] After a parcel is reassigned or the day is closed, the former courier no longer sees its phone number (after the phone is online).
- [ ] Head-office finance sees no phone number in this slice.
Blocks on: Q-15.

### R-058 No phone numbers where not needed
Statement: Cash, reconciliation and problem views shall not show recipient phone numbers.
Source: D-10
Priority: must
Acceptance:
- [ ] A search of all reconciliation and day's-problems screens in both languages finds no recipient phone.
- [ ] Any printed or exported cash summary contains no recipient phone.

### R-059 Users see only their own office
Statement: A clerk, manager or courier shall see only parcels, couriers and cash of their own office, apart from the lookup behaviour set by Q-26.
Source: D-10
Priority: must
Acceptance:
- [ ] A clerk of office A cannot list, open or search office B's couriers, assignments or cash figures.
- [ ] Courier A cannot see courier B's parcels or cash, even in the same office.
- [ ] A lookup for another office's parcel behaves as Q-26 says (default: status and holder only, no phone).
Blocks on: Q-26.

### R-060 Permission denied is clear
Statement: When a user tries something their role does not allow (for example a clerk assigning parcels or closing a day, a courier opening the cash screen), the system shall refuse, say in plain words that it is not available to their role and who can do it, and show none of the restricted data.
Source: D-10, D-02
Priority: must
Acceptance:
- [ ] Clerk tries assign and day closing, courier tries cash for another courier and registration: each is refused with a message naming the role needed.
- [ ] The refused screen contains no restricted figure or phone number.
- [ ] Each refusal is recorded with user and time.

### R-061 Local data on the courier phone is limited and cleared
Statement: The phone shall hold only the signed-in courier's own parcels, and shall remove them after all outcomes are sent and the retention time in Q-16 has passed, or when the courier signs out.
Source: D-10, A-06
Priority: must
Acceptance:
- [ ] After sign-out with 0 unsent outcomes, parcel data (including phone numbers) is no longer reachable on the phone.
- [ ] After sign-out with unsent outcomes, those outcomes stay until sent and are not visible to another user who signs in on the phone.
- [ ] No parcel of another courier is ever on the phone.
Blocks on: Q-16, Q-28.

### R-062 Traffic is encrypted
Statement: All traffic between browsers and the system shall be encrypted.
Source: D-10
Priority: must
Acceptance:
- [ ] Requesting any page by plain http is refused or redirected to https.
- [ ] The certificate is valid on the office PC and the courier phone (no browser warning).

### Cross-cutting: Session security (D-10, D-11)

### R-063 Each person signs in as themselves
Statement: Every staff member shall sign in with their own identity, and every action shall be recorded with that identity, including on shared office PCs.
Source: D-10, D-11 ("shared PCs"), brief purpose
Priority: must
Acceptance:
- [ ] Two clerks registering one parcel each in turn on the same PC produce 2 history entries with the correct 2 names.
- [ ] No shared or generic login exists in the role set.
Blocks on: Q-16 (who creates accounts).

### R-064 Idle sign-out on office PCs
Statement: An office PC session shall end after the idle time in Q-16, with a warning before it ends, and the screen shall then show no parcel data.
Source: D-10, D-11
Priority: must
Acceptance:
- [ ] After the idle time with no input, the sign-in screen shows; using the browser Back button then shows no parcel, phone or cash data.
- [ ] A warning appears the time in Q-16 before sign-out and any input extends the session.
- [ ] A registration in progress is discarded at sign-out (R-009).
Blocks on: Q-16.

### R-065 Sign-out in one action
Statement: A user can sign out from any screen in one action, and doing so clears the data on screen.
Source: D-10, D-11
Priority: must
Acceptance:
- [ ] From each of 5 clerk and manager screens, 1 interaction signs out.
- [ ] Browser Back after sign-out shows no data.

### R-066 Courier session while offline
Statement: A courier's signed-in state shall survive the offline period in Q-13 without requiring a connection, and shall require sign-in again after the time in Q-16.
Source: D-08, D-10
Priority: should
Acceptance:
- [ ] A courier signed in online can keep working through the full offline period in Q-13 without a sign-in prompt.
- [ ] After the maximum session time in Q-16 and a connection, sign-in is required before further use; unsent outcomes are kept.
Blocks on: Q-13, Q-16.

### R-067 Repeated failed sign-in
Statement: The system shall limit repeated failed sign-in attempts and tell the user how long to wait.
Source: D-10
Priority: should
Acceptance:
- [ ] After the number of failed attempts in Q-16 the account is blocked for the time in Q-16 and the message states the wait time.
- [ ] A correct sign-in after the wait succeeds.
Blocks on: Q-16.

### R-068 Lost or stolen courier phone
Statement: A manager can end a courier's session, and when that phone next connects it shall be signed out and the parcel data removed from it.
Source: D-10, A-06, A-16
Priority: should
Acceptance:
- [ ] After revoking, the next connection of that phone shows the sign-in screen and no parcel data.
- [ ] Unsent outcomes on that phone are handled as Q-28 says.
Blocks on: Q-28.

### Cross-cutting: Languages (D-09)

### R-069 Arabic and English switch
Statement: A user can switch between Arabic and English from any screen of the roles in Q-11, the choice shall be remembered for that user, and switching shall not lose entered data.
Source: D-09, A-07
Priority: must
Acceptance:
- [ ] Switching on each in-scope screen changes all visible text; a half-filled registration keeps its values.
- [ ] After sign-out and sign-in the last chosen language is used.
- [ ] The Arabic scope is stated as "all screens of clerk, manager and courier" and the number of screens covered equals the number of in-scope screens in the UX flows (counted by design-qa); any screen lacking Arabic is listed by name.
Blocks on: Q-11.

### R-070 Right-to-left layout
Statement: In Arabic, page direction, reading order, navigation, forms, tables and progress indicators shall run right to left, and directional icons shall point the way of reading.
Source: D-09
Priority: must
Acceptance:
- [ ] In Arabic, the first table column and the first form field are on the right, and a back or next icon points in the reading direction.
- [ ] In English the same screens run left to right; no screen shows mixed direction for its own chrome.
- [ ] Page direction is declared on the page itself (markup check on each screen).

### R-071 Mixed-direction text and numbers
Statement: Parcel IDs, phone numbers, amounts and addresses mixing Arabic and Latin text shall display in correct order in both languages, using the digit form in Q-29.
Source: D-09, A-53
Priority: must
Acceptance:
- [ ] With 6 sample strings (ID such as NE-123456, phone with +, amount with decimals, Arabic address with building number, Arabic name with Latin company, negative difference), each reads in the same order and with the same digits in Arabic and English views.
- [ ] A parcel ID copied from an Arabic screen and typed into lookup finds the parcel.
Blocks on: Q-29, A-53.

### R-072 All messages are translated
Statement: Every label, error message, empty-state message, status word, printed label text and SMS text in scope shall exist in Arabic and English, with no mixed-language screen.
Source: D-09, D-12
Priority: must
Acceptance:
- [ ] A string check of the content deck finds 0 in-scope strings without both versions.
- [ ] Switching to Arabic on each screen shows 0 English UI words other than parcel IDs, names and codes.

### R-073 Provisional Arabic is labelled
Statement: Arabic text not yet reviewed by a native speaker shall be marked provisional in the deck and in any mockup review bar.
Source: D-09, design-team-protocol section 4
Priority: should
Acceptance:
- [ ] The content deck states a review status per Arabic string set; unreviewed sets say "provisional".
- [ ] Each mockup's review bar says provisional until review is recorded.
Verified by: design check (design-qa): string-set review status in the content deck and review bar text in every mockup; the reviewer is not yet named.

### R-074 Layout survives Arabic length
Statement: Status words, amounts and buttons shall not be truncated in Arabic or English at the narrowest supported width.
Source: D-09, D-12
Priority: should
Acceptance:
- [ ] At 360 px, the longest status word and a 7-digit amount are fully visible in both languages.
- [ ] Buttons show their full label in both languages.
- [ ] The design contains a stress sample at 360 px, in both languages, showing the longest status word of the R-053 set (longest in that language) together with the amount 1,234,567.00.
Verified by: design check (design-qa) on the stress sample at 360 px.

### Cross-cutting: Accessibility

### R-075 Contrast
Statement: Text and controls shall meet the contrast ratios of the accessibility level in Q-17 (proposed: 4.5 to 1 for normal text, 3 to 1 for large text and control outlines).
Source: D-12, U-1, U-2 (outdoor phones), Q-17 (no client level given)
Priority: should
Acceptance:
- [ ] Measured contrast of every text and button colour pair in the design system, including brand orange and deep green on their backgrounds, meets the ratios in Q-17.
- [ ] Any pair below the ratio is listed as a finding.
Verified by: design check (accessibility-reviewer): measured contrast table for the design-system colour pairs.
Blocks on: Q-17.

### R-076 Status is never shown by colour alone
Statement: Every status, difference and warning shall carry a word in addition to any colour or icon.
Source: D-12, lead (00_strategy.md principle 2)
Priority: must
Acceptance:
- [ ] A greyscale view of each in-scope screen still allows each status and each difference to be read by its word.
- [ ] No status is conveyed by colour, icon or position alone.

### R-077 Keyboard use on office PCs
Statement: Every clerk and manager function shall be possible with the keyboard alone, with a visible focus indicator.
Source: D-11, U-1, Q-17
Priority: should
Acceptance:
- [ ] T1 and T2 can be completed with no mouse.
- [ ] The focused control is visible on every screen (outline at least 2 CSS px).
Blocks on: Q-17, Q-14 (scanner as keyboard input).

### R-078 Text size and zoom
Statement: Body text shall be 16 CSS px or larger on phones and office PCs, and every screen shall remain usable at 200 percent zoom.
Source: D-12, U-1, U-2
Priority: should
Acceptance:
- [ ] Computed body text size is at least 16 px on every in-scope screen.
- [ ] At 200 percent zoom, no function becomes unreachable and no text is cut off.
Verified by: design check (accessibility-reviewer or design-qa): computed font sizes and a 200 percent zoom pass on every in-scope screen.
Blocks on: Q-17.

### R-079 Messages say what happened and what to do
Statement: Every error and refusal message shall be in plain words, next to the thing that needs fixing, and say what to do next, with no codes.
Source: D-12, U-1 (low-to-medium skill), D-04 (1 hour of training)
Priority: should
Acceptance:
- [ ] Each message in the content deck has a "what happened" and a "what to do" part.
- [ ] No message contains a numeric error code or technical term.

### R-080 One main action per screen
Statement: Each screen shall have no more than one primary action, and no screen shall carry charts.
Source: D-12 (calm; dislikes busy dashboards with many charts), lead (00_strategy.md principle 2)
Priority: should
Acceptance:
- [ ] Count of primary actions per in-scope screen is 1 or fewer.
- [ ] No in-scope screen contains a chart.

### R-081 A new clerk is productive after 1 hour
Statement: A new clerk with 1 hour of training shall register parcels, print labels and answer lookups without help.
Source: D-04, U-1
Priority: must
Acceptance:
- [ ] In a pilot test, each of 5 new clerks, after 60 minutes of training, registers 3 parcels with labels and answers 2 lookups unaided; at least 4 of 5 succeed (simulated until real clerks are available).
- [ ] A first-time user with no parcels sees a start state that names the first action in words.
Blocks on: A-02 (pilot timing).

### Non-functional

### R-082 Browser and device baseline
Statement: The system shall work on the browsers and devices in Q-18, with nothing installed on office PCs.
Source: D-11, A-13, A-16
Priority: must
Acceptance:
- [ ] All clerk and manager functions run on the oldest office PC supplied by the client, in the named browser, with no install, plug-in or extension prompt.
- [ ] All courier functions run on the cheapest Android phone supplied by the client at 360 px width.
- [ ] The system names in words any unsupported browser it detects instead of showing a blank or broken page.
Blocks on: Q-18, Q-39.

### R-083 Response time
Statement: On the oldest office PC with the connection in Q-31, a lookup or save shall show its result within the time in Q-31 (proposed: median 2 seconds, 95th percentile 3 seconds).
Source: D-03 job 5, D-11, D-12 ("fast")
Priority: must
Acceptance:
- [ ] Over 100 lookups, the median time from submit to result is within Q-31 and the 95th percentile too.
- [ ] Over 100 registrations saves, same.
Blocks on: Q-31.

### R-084 Courier list load time
Statement: A courier's list of 40 parcels shall load on the connection in Q-31 within the time in Q-31 (proposed: 5 seconds), and show a state while loading.
Source: U-2, D-12
Priority: should
Acceptance:
- [ ] Measured load of 40 parcels on the throttled connection of Q-31 is within the limit in 9 of 10 runs.
- [ ] A visible loading state appears within 1 second of opening the list.
Blocks on: Q-31.

### R-085 Volume
Statement: The system shall handle about 1,800 parcels a day across 14 offices, 350 a day at the busiest office, and about 160 signed-in users at once, without leaving the response times in R-083.
Source: brief context, U-1 to U-4 counts (14 x (2 + 1 + 8) + 3)
Priority: should
Acceptance:
- [ ] Load test of 1,800 registrations over 8 hours with 160 simulated users keeps R-083 within limits.
- [ ] The busiest-office test (350 registrations, 8 couriers syncing 40 outcomes each at the same time) completes with 0 lost outcomes.
Verified by: build only (load test on the built system); no design evidence expected.
Blocks on: Q-31.

### R-086 Availability
Statement: The system shall be available during office working hours at the level in Q-31.
Source: D-12 ("trustworthy"), D-04
Priority: should
Acceptance:
- [ ] Monitoring over 30 days shows availability at or above the level in Q-31 during the hours in Q-31.
- [ ] Planned maintenance falls outside those hours.
Verified by: build and operations only (monitoring of the running system); no design evidence expected.
Blocks on: Q-31.

### R-087 Saving is unambiguous
Statement: Whenever a user saves a registration, outcome, hand-in or closing, the system shall show clearly whether it was saved, and a confirmed save shall survive a reload.
Source: D-12 ("trustworthy"), D-04
Priority: must
Acceptance:
- [ ] Cutting the connection during a save shows either "saved" or "not saved, nothing was lost, try again", never an unclear state.
- [ ] After a "saved" confirmation, reloading the page shows the same data.
- [ ] A double click on save creates 1 record, not 2.

### R-088 Retention and audit trail
Statement: Status history, custody history, reconciliation records and SMS records shall be kept for the period in Q-25 and shall not be deleted before it ends.
Source: D-10, A-05, brief purpose
Priority: should
Acceptance:
- [ ] A record older than 12 months in the test set is still retrievable unless Q-25 sets a shorter period.
- [ ] No role has a control that deletes parcel history.
Blocks on: Q-25.

### R-089 Manager absence
Statement: Another office user can be given the manager role for a day so that assignment and reconciliation can continue when the manager is absent.
Source: U-3 (1 manager per office), D-03 jobs 2 and 4
Priority: should
Acceptance:
- [ ] A user with the manager role for the day can assign and close; the history shows that user's name.
- [ ] The extra role ends at the time set and cannot see other offices.
Blocks on: Q-32.

### Added in fix round 1

### R-090 Hub batch shortfall record
Statement: When a hub batch is finished with fewer parcels confirmed than the count entered as sent by the hub, the system shall keep a shortfall record for that batch with the number sent, received and missing, the hub's claim, the office's claim, who recorded it and when, naming no one as responsible, until the missing number is reduced to zero.
Source: brief purpose, D-04 (lost in handover), D-03 job 1 ("from the hub"), D-05 (tracking statuses)
Priority: must
Acceptance:
- [ ] Finishing a batch of 20 with 18 received creates one record showing sent 20, received 18, missing 2, both claims, user and time, with no parcel ID invented; a batch of 20 with 20 received creates none.
- [ ] A clerk or manager of the office can open the record after the batch is finished, including on a later day.
- [ ] When one missing parcel arrives later, a clerk or manager registers it (R-002) linked to the record: missing reads 1, and the record still shows the original 2, the late parcel's ID, user and time. At 0 the record is closed and remains readable.
- [ ] A wrong count can be corrected only by a new entry with a reason, user and time; the original count stays and no control deletes the record (R-051).
- [ ] An open record appears in the manager's problem list (R-052) and its missing units are counted for the month it was recorded (R-054).
- [ ] The record shows no recipient phone number and is not visible to couriers or to other offices.
Blocks on: Q-14, Q-23, Q-90.

### R-091 Record a missing parcel as found
Statement: A clerk or manager can record that a parcel reported missing has been found, or was reported in error, stating who holds it now and a note, as a new history entry that keeps the original report.
Source: brief purpose, D-04, D-12 ("trustworthy")
Priority: must
Acceptance:
- [ ] From a parcel with status reported missing, saving "found" requires the kind (found, or reported in error), the current holder (this office, or a named courier of the office) and a note; the history then shows the original report with both claims and the new entry with user and time.
- [ ] With holder "this office" the status is received at office and the parcel can be assigned; with a courier it is assigned, not confirmed (R-048), and that courier can record an outcome.
- [ ] The parcel leaves the problem list, the missing count drops by 1, and the monthly figures follow R-054.
- [ ] A courier has no control to record "found" (R-060).
Blocks on: Q-90, Q-37.

### R-092 What happens after a failed delivery or a carry-over
Statement: After the office confirms back a parcel with outcome absent, refused or wrong address (R-049), the manager can decide for it either a new delivery attempt or return to sender, and a parcel carried over at closing (R-041) stays with its courier for the next day.
Source: D-03 jobs 2, 3 and 4, brief purpose, D-04, D-05 (tracking statuses)
Priority: must
Acceptance:
- [ ] After return confirmation the parcel has status returned to office, holder the office, shows its earlier outcome, is not assignable, and is listed as awaiting a decision until the manager decides, on that day or any later day.
- [ ] Choosing a new attempt gives status received at office and puts the parcel in the assignable set (R-015); once assigned it appears on the courier's list, takes a new outcome (R-022), and the history keeps every earlier attempt.
- [ ] Choosing return to sender gives status to be returned to sender, held by the office and not assignable; when an office user records the handover to the sender (user, time) the status is returned to sender and the holder is returned.
- [ ] Each decision is a history entry with user and time; until the handover to the sender is recorded the manager can change it with a new entry; a clerk cannot make the decision (R-060).
- [ ] A carried-over parcel with no outcome appears next day on the same courier's list, marked carried over with the original date, without a new assignment; the courier can record an outcome and the manager can reassign it (R-018).
- [ ] No limit on the number of attempts is enforced (A-38).
Blocks on: Q-20, Q-21.

### R-093 Edit a registered parcel
Statement: A clerk can correct the data of a registered parcel until it is first assigned, and the manager can correct it afterwards until it is delivered or returned to sender, with every change kept in history; the parcel ID never changes and there is no cancellation.
Source: U-1 (often interrupted, low-to-medium skill), D-03 job 1, D-05 (SMS needs the right number), D-12 ("trustworthy")
Priority: should
Acceptance:
- [ ] Before first assignment a clerk changes the address: lookup shows the new value and the history shows old value, new value, user and time.
- [ ] After first assignment a clerk is refused with a message naming the manager (R-060); the manager can make the change; after delivered or returned to sender neither has an edit control.
- [ ] Edits pass the same checks as registration (R-001, R-008); later SMS go to the new number; old phone values in history follow R-057.
- [ ] A change to any printed label field (R-004) marks the label as not printed (R-005) until reprinted; a change of zone or weight shows the new table price (R-007).
- [ ] An assigned parcel's changes reach the courier's phone at the next connection. If an outcome recorded offline used a COD amount that has since been edited, it is kept, flagged as a conflict (R-029) and shows both amounts.
- [ ] No role has a control that cancels or deletes a parcel.
Blocks on: Q-27.

## Ambiguity log
Format: Q-xx | question | why it matters | proposed default | blocks.

Q-10 | Pricing (D-13): simple price table (weight bands, three zones) or configurable rules per customer type (up to ten types, discounts, fuel surcharge, COD fee)? Client said both and did not resolve. | Either answer changes scope a lot; configurable pricing is an admin feature with its own screens. | Weight bands and three zones as a read-only price table; configurable pricing out of scope (lead default). Needs client decision. | blocks: R-007
Q-11 | Does every role need Arabic and English, or is some role or screen single-language? Is Arabic needed for every screen or a named subset? | Doubles content and test work for each screen; A-07 only assumes both. | Arabic and English on all screens, messages and labels of clerk, manager and courier (A-07, A-30). Needs client decision. | blocks: R-069, R-072
Q-12 | Which status events send an SMS, in which language (A-18), via which provider (A-03), and is delivery confirmation needed? | SMS is a must-have (D-05) but provider and language limits are unknown. | SMS on: registered, assigned/out for delivery, delivered, absent, refused, wrong address; one SMS per event; language of the recipient unknown so Arabic plus English in one SMS; no delivery receipt tracking. | blocks: R-055
Q-13 | How long must the courier flow work offline, and how fast must sync follow reconnection? | "A few hours" (D-08) is not testable; A-14 assumes a working day. | Works fully offline for 12 hours; sync starts within 60 seconds of connection and finishes within 5 minutes for 40 outcomes. | blocks: R-025, R-027, R-066
Q-14 | Does the parcel ID come from the system or from the hub, and do offices have barcode scanners? | Sets the format of the ID and the label code, and the lookup speed on scan. | System creates the ID (prefix by office, no hub ID known, A-08); barcode printed on the label; scanner acting as keyboard input if present, otherwise typed. Needs client decision (A-36). | blocks: R-001, R-004, R-047, R-077, R-090
Q-15 | Which role sees recipient phone numbers (A-15)? | Core of D-10. | Clerk yes; manager yes; courier only for parcels currently assigned to them; finance no (out of scope); label does not print the phone. | blocks: R-004, R-057
Q-16 | Session security values: idle sign-out time on office PCs, warning time, max courier session on phone, local data retention on phone, failed-attempt limit and lock time; who creates and resets user accounts? | Shared old PCs and phones with personal data (D-10, D-11). | Idle 10 minutes, warning 60 seconds before; courier session 24 hours; phone data removed 24 hours after last sync and sign-out; 5 failed attempts then 15 minutes lock; accounts created and reset by head office administrator (outside this slice). | blocks: R-019, R-061, R-063, R-064, R-066, R-067
Q-17 | Which accessibility level does the client want? | No level is stated. | WCAG 2.2 level AA; touch targets 48 px on courier screens, overriding any smaller component minimum there; keyboard-operable on office PCs. Needs client decision (A-42). | blocks: R-032, R-075, R-077, R-078
Q-18 | Which browsers and versions, and which phone models and Android versions must work (A-13, A-16)? | "Modern browser" and "old PCs" can conflict. | Current and previous major versions of Chrome, Edge and Firefox on office PCs; the Android default browser or Chrome from the last 5 years on phones, no install. Client to name the oldest PC and cheapest phone. | blocks: R-025, R-082
Q-19 | COD collection rules: is the courier's amount pre-filled with the expected amount or entered by the courier, can the courier accept part payment, and may it differ at all? | Pre-fill is fast (T3) but can hide differences; part payment changes reconciliation. | Expected amount shown but the courier confirms it explicitly (counts as a tap, not typing); a different amount is allowed with a reason; no part-delivery. Needs client decision (A-34). | blocks: R-023, R-024, R-035
Q-20 | What happens after absent, refused or wrong address: re-attempt, how many, return to sender, who decides? | Decides statuses and custody after failure. | Parcel returns to the office; manager decides re-attempt or return to sender; no automatic attempt limit; the handover to the sender is recorded by an office user, with no courier delivery of returns in this slice. Needs client decision (A-38, A-39). | blocks: R-022, R-041, R-053, R-092
Q-21 | Day closing rules: cutoff time, reopening after close, tolerance for small differences, parcels without outcome at close. | Locks cash records. | No tolerance (any difference highlighted); closing by manager only; corrections with a reason, no reopening; unresolved parcels either returned to office or carried over with the courier; a doorstep difference needs no manager reason beyond the courier's. Needs client decision (A-35, A-39). | blocks: R-031, R-037, R-038, R-041, R-043, R-092
Q-22 | Currency and decimals? | Amount display and validation. | One currency, 2 decimals, currency shown in words or symbol on every amount (A-31). | blocks: R-024, R-035, R-044
Q-23 | Does the hub send a manifest (list or count) with each batch (A-08)? | Receipt confirmation compares against it. | The hub gives a paper or spoken count, entered by the clerk as the count sent; no IDs known in advance, so a shortfall is recorded per batch. Needs client decision, including whether the hub can supply a manifest or IDs (A-36, A-37). | blocks: R-002, R-017, R-047, R-090
Q-24 | How is the physical handover to a courier confirmed? | Core of the lost-in-handover pain. | Courier confirms the count and each parcel on their phone each morning; the manager sees unconfirmed. | blocks: R-048
Q-25 | Data retention period (A-05). | Legal limits can force deletion or retention. | Keep all history and cash records for at least 12 months; no deletion function in this slice. | blocks: R-088
Q-26 | May a clerk look up a parcel that belongs to another office? | "Where is parcel X" may involve parcels from the hub or other offices; D-10. | Yes for status, holder and last update only; no phone, no cash; message otherwise says parcel is at another office. | blocks: R-012, R-013, R-059
Q-27 | Who may edit or cancel a parcel after registration, and until when? | Not in brief; affects history and SMS. | Clerk edits until first assigned; manager afterwards until delivered or returned to sender; all edits are history entries; no cancellation in this slice. Needs client decision (A-41). | blocks: R-093
Q-28 | Own or company phones (A-06); what happens to unsent data on a lost phone? | Revocation and data removal cannot reach an offline phone. | Courier signs in with own identity on any phone; revocation takes effect on next connection; unsent outcomes on a revoked phone are lost and the manager is told which parcels have no outcome. | blocks: R-061, R-068
Q-29 | Digit form in Arabic screens: Western digits (0 to 9) or Eastern Arabic-Indic digits, for IDs, phones, amounts? | Mixed text and scanning (A-53). | Western digits (0 to 9) in both languages for IDs, phones and amounts. | blocks: R-006, R-044, R-071
Q-30 | When does the sender pay the fee (at counter, account, or on delivery), and does counter cash enter the daily reconciliation? | Only COD is described as reconciled; counter cash could be a second flow. | Reconciliation covers COD only; counter payment is recorded as paid or not paid on the parcel and not reconciled in this slice. | blocks: R-007
Q-31 | Performance numbers: connection speed, response time limits, availability level and working hours. | "Fast" and "trustworthy" need numbers; none given. | Office PC on 2 Mbps; courier phone on 1 Mbps mobile data; median 2 s and 95th percentile 3 s; courier list of 40 parcels in 5 s; 99.5 percent availability in office hours (client to give hours). | blocks: R-083, R-084, R-085, R-086
Q-32 | Who covers the manager when absent? | One manager per office (U-3). | A second office user can be given the manager role for a day. | blocks: R-089
Q-33 | Country and phone number format? | Phone check and SMS delivery. | Client to name the country; accept national and international forms and store one international form. | blocks: R-001, R-008
Q-34 | How fast must hub batch registration be? | Hub parcels arrive in batches of up to 350 a day; T2 covers walk-ins only. | After the first parcel, each next hub parcel in at most 3 interactions plus typing. | blocks: R-002
Q-35 | When is a parcel "not moved" (stuck)? | Day's problems list needs a rule. | Received at office but unassigned by next morning; assigned but not confirmed by 10:00; held by a courier with no outcome at closing. | blocks: R-052
Q-36 | Is proof of delivery (signature, photo, code) needed? | Brief lists none; affects courier task budget T3. | None in this slice; not a requirement. | blocks: none (no requirement)
Q-37 | What are today's numbers for lost parcels per month and for reconciliation time per office? | The success measures (D-04) need a baseline. | Client supplies numbers; the first 4 weeks of use serve as the baseline if not. | blocks: R-040, R-054, R-091
Q-38 | What is the usual maximum parcels per courier per day for the workload notice? | U-2 says 25 to 40. | 40 | blocks: R-020
Q-39 | Can couriers install anything on their phone, or must the courier flow run in the phone browser (A-16)? | Offline use is harder in a plain browser; an install may be impossible. | Runs in the phone browser with no install; if offline limits make that impossible, return to client. | blocks: R-025, R-082
Q-40 | (from research) What outcome reasons do couriers need beyond delivered, absent, refused, wrong address (for example rescheduled)? | Defines the outcome list and statuses; Bosta lists 13 reasons (reported in 02_sources.md), too long for a small screen. | The four named outcomes plus "other" with a short note. | blocks: R-022, R-053
Q-41 | (from research) Does a courier hold a cash balance across days, or is cash handed in daily? | Changes reconciliation from daily to running balance. | Cash is handed in each day; no balance carried; unhanded cash shows as a difference on that day. | blocks: R-035, R-038
Q-42 | (from research) Does the manager see expected cash before entering the counted hand-in, or count blind? | Showing expected first can bias counting. | Hand-in entered first; cash collected and the hand-in difference shown after entry (here "expected" in the question means cash collected). Needs client decision. | blocks: R-023, R-035
Q-43 | (from research) Label size, printer model and label content; sample label. | Layout and Arabic printing depend on it. | A6 thermal, content as R-004; client to supply the printer model or a sample label. | blocks: R-004, R-006
Q-44 | (from research) Does lookup accept phone or sender name, or the ID only? | Callers often have no ID. | Accept ID, full phone number and sender name (A-50). | blocks: R-012
Q-90 | Custody accountability: when the hub says it sent a parcel and the office says it did not receive it, who is accountable, and what does the system record or show? | This is the client's core pain; the research found no precedent. | The system records both claims, the confirmation times and users, and names no one as responsible; the client defines accountability and any consequence outside the system. Needs client decision. | blocks: R-046, R-047, R-050, R-090, R-091
Ranges used: Q-10..Q-44 and Q-90 (Q-10..Q-39 mine, all used; Q-40..Q-44 research, Q-90 lead). Q-36 has no requirement on purpose.

New assumptions (range A-30..A-49)
A-30 | assumed | Arabic and English are needed for all screens of clerk, manager and courier (from A-07; see Q-11).
A-31 | assumed | One currency across all 14 offices (inferred from "one country").
A-32 | assumed | A hub batch arrives physically with a count that is paper or spoken, not electronic (from A-08).
A-33 | assumed | Office PCs cannot be assumed to have barcode scanners (from D-11 "old shared PCs"; see Q-14).
A-34 | assumed, needs client decision (simulated trial) | A courier may collect an amount different from the COD amount with a reason (Q-19); cash due, cash collected and handed in are kept apart, differences of either kind have no tolerance and are never netted.
A-35 | assumed, needs client decision (simulated trial) | The courier's reason is enough for a doorstep difference at day closing; the manager sees it but need not add a reason (Q-21).
A-36 | assumed, needs client decision (simulated trial) | The hub supplies only a count and the office creates parcel IDs (Q-14, Q-23), so missing hub parcels are tracked as a number on the batch, with no placeholder parcels.
A-37 | assumed, needs client decision (simulated trial) | A hub shortfall is reduced only by a late arrival or a reasoned count correction; units not received count as lost for the month the shortfall was recorded (Q-23, Q-37).
A-38 | assumed, needs client decision (simulated trial) | The manager decides re-attempt or return to sender, with no attempt limit; an office user records the handover to the sender (Q-20).
A-39 | assumed, needs client decision (simulated trial) | A carried-over parcel keeps its assignment and receipt confirmation into the next day (Q-20, Q-21).
A-40 | assumed, needs client decision (simulated trial) | A missing parcel later found, or reported in error, is not counted as lost but is counted separately in the month of the report (Q-37).
A-41 | assumed, needs client decision (simulated trial) | Clerk edits until first assignment, manager until delivered or returned to sender, including the COD amount before delivery; no cancellation (Q-27).
A-42 | assumed, needs client decision (simulated trial) | Courier touch targets are 48 by 48 CSS px; a 44 px general component minimum does not apply to courier screens (Q-17, D-12).
New decisions (range D-30..D-49): none. No client decision was made in this round.

## Coverage check
Jobs in brief: 5, jobs with at least one requirement: 5 (job 1: R-001 to R-009, R-093; job 2: R-015 to R-020, R-092; job 3: R-021 to R-034, R-092; job 4: R-035 to R-045, R-092; job 5: R-010 to R-014).
Cross-cutting areas with requirements: custody R-046 to R-054 and R-090 to R-092, SMS R-055 and R-056, privacy R-057 to R-062, session security R-063 to R-068, languages R-069 to R-074, accessibility R-075 to R-081, non-functional R-082 to R-089.
Task budgets: T1 = R-010, T2 = R-003, T3 = R-023, T4 = R-015, T5 = R-039.
Empty, error, offline and permission-denied states per job:
- Job 1: empty R-009 and first-time R-081; error R-001, R-005, R-008; offline R-014; permission R-060.
- Job 5: empty R-013; error R-014; offline R-014; permission R-059, R-060.
- Job 2: empty R-019; error R-017; offline R-029; permission R-060.
- Job 3: empty R-033, R-026; error R-024, R-029; offline R-025 to R-030; permission R-021, R-060.
- Job 4: empty R-045; error R-038, R-042; offline R-042; permission R-060.
Verification marks on requirements without a screen trace: design check R-073, R-074, R-075, R-078; build or operations only R-085, R-086. Screen tracing of all other ids belongs to UX.
Counts (counted by text search of this file): requirements 93, R-001 to R-093 (must 62, should 30, could 1); Source lines 93 (every requirement has one); acceptance checks 250; ambiguity questions 36 (Q-10..Q-39 = 30, Q-40..Q-44 = 5, Q-90 = 1); musts with 2 or more checks: 62 of 62.
