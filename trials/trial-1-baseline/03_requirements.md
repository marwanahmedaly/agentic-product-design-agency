# Requirements
Author: requirements-analyst, 2026-12-03. Inputs read: 01_brief.md, 01_decision_log.md, 01_assumptions.md, 02_patterns/ (P-02..P-05, P-08 read in full; P-01, P-06, P-07 judged by 02_critique.md and 02_sources.md only), 02_sources.md, 02_critique.md.

Evidence tags used on each requirement: `client said` (brief/D-xx), `low` (job 1, job 5 and handover; traced to brief only, not to patterns as proof), `inferred` (from what is stated in the line), `brief only, no research` (SMS, phone visibility), `assumed` (my target, needs confirmation).
Research limitation (C-06): evidence comes from dispatcher and POS products, one MENA product; fit to low-end Android, old shared PCs and low-skill clerks is inferred.

## Scope summary and Out of scope
Scope (trial core slice): J1 clerk registers a parcel and prints a label; J2 manager assigns parcels to couriers; J3 courier outcome and COD entry, including offline; J4 end-of-day cash reconciliation per courier and per office; J5 "where is parcel X" lookup.
Also in scope: custody checks at handover/receiving (D-03), role-based visibility of recipient phone numbers (D-10), SMS status triggers (D-05), Arabic/English with RTL (D-09), tracking statuses.
Out of scope:
- Head-office finance cross-office view (U-4) and paying offices their share
- SMS provider configuration, SMS wording and provider choice (only the status trigger is specified)
- Route planning suggestions (D-06 nice-to-have)
- Customer self-service tracking page (D-06)
- Pricing configuration screens and configurable pricing rules (see Q-01)
- Brief non-goals (D-07): accounting/general ledger, payroll, fleet maintenance, customer accounts or invoicing portal

## Requirements

### J1 Register a parcel and print a label

### R-001 Register a parcel with required details
Statement: A clerk can register a parcel (walk-in) by entering sender, recipient name, recipient phone, delivery address, weight, distance zone, and whether it is cash on delivery with the amount to collect.
Source: D-03 (job 1), D-05, brief U-1
Priority: must
Evidence: low (brief only; P-07 is provisional and not used as proof). Field list is inferred from the brief (pricing by weight and zone, COD, SMS to recipient phone).
Acceptance:
- [ ] A parcel cannot be saved unless all required fields have a value; the saved record shows each value.
- [ ] A COD parcel cannot be saved without an amount greater than zero; a non-COD parcel stores no COD amount.
- [ ] Zone is chosen from the zone list of the office network (list per A-09; count not fixed, see Q-01).

### R-002 Unique parcel identifier
Statement: The system shall give every registered parcel one identifier that is unique across all 14 offices and never reused.
Source: D-03 (jobs 1 and 5)
Priority: must
Evidence: low (inferred: lookup and custody need an unambiguous key).
Acceptance:
- [ ] Registering 2 parcels with identical sender, recipient and address yields 2 different identifiers.
- [ ] The identifier appears on the saved record, on the label and in lookup results, in the same form.

### R-003 Register parcels arriving from the hub
Statement: A clerk can register parcels received from the central hub at the office, so that they enter the same status flow as walk-in parcels.
Source: D-03 (job 1 "walk-in or from the hub"), A-08
Priority: must
Evidence: low. Assumes hub parcels are entered at the office (A-08); see Q-05.
Acceptance:
- [ ] A hub parcel can be registered with the same required details as R-001 and then appears in the office's unassigned list (R-012).
- [ ] The record marks the source as hub or walk-in.

### R-004 Price calculated at registration
Statement: The system shall calculate and show the price for a parcel at registration from the pricing rule in force (Q-01).
Source: D-13 (open), brief business context (price per weight and zone)
Priority: must
Evidence: client said (both pricing statements); scope unresolved, see Q-01.
Acceptance:
- [ ] For a given weight and zone, the price shown equals the value in the agreed price table for that pair (test with at least 3 weight/zone pairs).
- [ ] The price is stored on the parcel and does not change if the price table is later edited.

### R-005 Print a label
Statement: A clerk can print a label for a registered parcel directly after saving, in one action, without leaving the registration flow.
Source: D-03 (job 1), D-05
Priority: must
Evidence: low (brief only). Size and printer unknown, see Q-04.
Acceptance:
- [ ] After saving a parcel, one action produces the print job for that parcel's label.
- [ ] The printed label matches the parcel record (identifier, recipient, address) on 5 test parcels.
- [ ] Printing works from the office PC with nothing installed beyond the browser (D-11), or the exception is raised in Q-04.

### R-006 Label content
Statement: The label shall show the parcel identifier in human-readable form and in a machine-readable code, recipient name, delivery address, receiving office, and the COD amount when COD.
Source: D-03 (job 1), D-05
Priority: should
Evidence: low; content inferred. Machine-readable code depends on Q-05; whether the recipient phone is printed depends on Q-04 and D-10 (default: not printed).
Acceptance:
- [ ] A label for a COD parcel shows the amount; a label for a non-COD parcel shows no amount.
- [ ] The identifier on the label can be read by a person and typed into lookup (R-044) with a successful match.

### R-007 Reprint a label
Statement: A clerk can reprint the label of an existing parcel, and each reprint is recorded with user and time.
Source: D-03 (job 1)
Priority: should
Evidence: low; inferred (labels get damaged, printers jam).
Acceptance:
- [ ] Reprint is available from the parcel record and produces the same identifier.
- [ ] The parcel history shows the reprint with user and time.

### R-008 Printing failure does not lose the parcel
Statement: If printing fails or no printer is reachable, the system shall keep the saved parcel and let the clerk retry printing.
Source: D-03 (job 1), brief risks (weak internet, old shared PCs)
Priority: must
Evidence: low; inferred.
Acceptance:
- [ ] With the printer disconnected, saving a parcel still succeeds and the parcel shows as "label not printed".
- [ ] After the printer is reconnected, printing from the parcel record succeeds and clears that mark.

### R-009 Registration validation messages
Statement: When required data is missing or invalid, the system shall say which field and why, keep everything already typed, and not save the parcel.
Source: D-03 (job 1), D-04 (new clerk productive after 1 hour), U-1 (low-to-medium skill, interrupted)
Priority: must
Evidence: low; inferred.
Acceptance:
- [ ] Submitting with 3 empty required fields names all 3 and keeps the other entered values.
- [ ] A recipient phone that is not a valid number for the country is rejected with a message (number format: Q-02 and A-09 context).
- [ ] An interrupted clerk who leaves the form open and returns within the session finds typed values still present.

### R-010 Registration speed target
Statement: A trained clerk can register a walk-in parcel and start its label print in at most 90 seconds.
Source: D-03 (job 1 "quickly"), D-04
Priority: should
Evidence: assumed (the 90 s figure is my proposal; the client gave no number). See Q-16.
Acceptance:
- [ ] In a timed test of 10 registrations by 2 clerks with 1 hour of training, the median is 90 seconds or less.
- [ ] The count of keystroke-free choices (zone, COD yes/no) does not exceed 2 per parcel.

### R-011 Connection loss in the office does not lose data
Statement: If the connection drops while a clerk is saving a parcel, the system shall tell the clerk plainly that it is not saved and keep the typed data so it can be saved again.
Source: brief risks (weak internet in offices), D-03 (job 1)
Priority: should
Evidence: assumed scope: offline support for office staff is not stated (D-08 covers couriers only); see Q-17.
Acceptance:
- [ ] With the connection cut during save, the user sees a not-saved message within 10 seconds and typed data is still present.
- [ ] After reconnecting, saving once creates exactly one parcel (no duplicate).

### J2 Assign parcels to couriers

### R-012 Unassigned parcels list for the manager
Statement: An office manager can see all parcels at the office that are received but not yet assigned to a courier.
Source: D-03 (job 2), U-3
Priority: must
Evidence: client said (job); list content inferred.
Acceptance:
- [ ] A parcel registered or received at the office appears in the list and disappears once assigned.
- [ ] The list shows only the manager's office parcels.

### R-013 Assign many parcels to one courier in one action
Statement: An office manager can select multiple parcels and assign them to a chosen courier in one action.
Source: D-03 (job 2), D-05
Priority: must
Evidence: inferred from P-02 (adapted, medium; both examples are map dispatcher tools); volume basis is the busiest office at about 350 parcels a day.
Acceptance:
- [ ] Selecting 40 parcels and assigning them takes one assign action and all 40 show the same courier afterwards.
- [ ] The assign action is visible as a labelled control; it does not depend on right-click or keyboard modifiers (office PCs and manager skill unknown, A-17).
- [ ] A parcel already assigned to another courier cannot be silently overwritten; the manager is told before reassigning (see R-015).

### R-014 Know who has what
Statement: An office manager can see, for each courier, the number of parcels and the list of parcels assigned for today.
Source: D-03 (job 2 "know who has what")
Priority: must
Evidence: client said (job); layout not specified.
Acceptance:
- [ ] The per-courier count equals the number of parcels listed for that courier in a test with 8 couriers and 200 parcels.
- [ ] Opening a courier shows each parcel's current status.

### R-015 Reassign a parcel
Statement: An office manager can move a parcel from one courier to another, and the system shall record who moved it, when, from whom and to whom.
Source: D-03 (job 2), D-03 (custody pain)
Priority: should
Evidence: inferred.
Acceptance:
- [ ] After reassign, both couriers' counts update and the history shows the move with user and time.
- [ ] A parcel with a final outcome (delivered) cannot be reassigned.

### R-016 Empty and blocked states for assignment
Statement: When there are no unassigned parcels, or no courier available to assign to, the system shall say so in plain words.
Source: D-03 (job 2), U-3
Priority: should
Evidence: inferred (unspoken states).
Acceptance:
- [ ] With zero unassigned parcels the manager sees a message that none are waiting, not a blank area.
- [ ] With zero couriers set up for the office, assign is not offered and a message says why.

### R-017 Optional auto-fill of assignments
Statement: An office manager can ask the system to propose an even split of selected parcels across couriers (by fewest parcels or by zone) and then accept or change the proposal.
Source: D-03 (job 2); D-06 excludes route planning
Priority: could
Evidence: inferred from P-02 (verdict adapt, medium); distance optimisation is out of scope.
Acceptance:
- [ ] A proposal for 40 parcels over 4 couriers differs by at most 1 parcel per courier when "fewest parcels" is used.
- [ ] Nothing is assigned until the manager accepts.

### J3 Courier records outcome and cash

### R-018 Courier sees own assigned parcels
Statement: A courier can see today's parcels assigned to them, and only those.
Source: D-03 (job 3), U-2, D-10
Priority: must
Evidence: client said (job); visibility rule inferred from D-10.
Acceptance:
- [ ] A courier with 30 assigned parcels sees 30 and no parcel of another courier.
- [ ] A parcel reassigned away (R-015) disappears from the first courier's list after the next sync.

### R-019 Record one of four outcomes
Statement: A courier can record exactly one outcome per parcel from the fixed list: delivered, recipient absent, refused, wrong address.
Source: D-03 (job 3), D-05
Priority: must
Evidence: client said (list); fixed-list approach inferred from P-03 (adopt, medium).
Acceptance:
- [ ] Each of the 4 outcomes can be saved on a test parcel and appears in the manager's view with the courier and time.
- [ ] A parcel cannot hold two outcomes at once; recording a second one replaces the first only through R-029.
- [ ] No outcome other than the four is selectable.

### R-020 Cash amount required for delivered COD parcels
Statement: The system shall require a collected amount before a COD parcel can be marked delivered. The expected amount may be shown as a reference but shall not be recorded unless the courier enters or confirms it (see R-079). [Fix round 1: "offered as the starting value" removed, source C-08.]
Source: D-03 (job 3), D-05, brief context (about 60% COD)
Priority: must
Evidence: inferred from P-03 (adopt, medium; the cash gate comes from vendor pages).
Acceptance:
- [ ] Marking a COD parcel delivered without an amount is refused with a message.
- [ ] A non-COD parcel can be marked delivered without any amount.
- [ ] The amount saved is the amount the courier confirmed, not silently the expected value.

### R-021 Collected amount that differs from expected
Statement: When the collected amount differs from the expected COD amount, the system shall require the courier to mark it as a difference, and the manager shall be able to see it.
Source: D-03 (jobs 3 and 4)
Priority: should
Evidence: inferred (P-03 notes partial payment or wrong number can occur).
Acceptance:
- [ ] Entering 90 for an expected 100 saves only after the difference is acknowledged, and the parcel shows in the manager's discrepancy view.
- [ ] Entering exactly the expected amount needs no extra step.

### R-022 Courier blocked by the cash rule can proceed
Statement: When a courier cannot complete a COD parcel under R-020, the manager can complete it on the courier's behalf with a reason, and the action is recorded.
Source: D-03 (job 3), D-03 (job 4)
Priority: should
Evidence: inferred from P-03 (force-complete route); authority rules in Q-13.
Acceptance:
- [ ] A manager override requires a reason and appears in history with the manager's name.
- [ ] A courier cannot perform this override.

### R-023 Record outcomes with no connection
Statement: A courier can record outcomes and collected amounts with no internet for the offline limit (Q-03), without any loss of entered data.
Source: D-08, A-14
Priority: must
Evidence: client said ("a few hours"); P-04 (adopt, medium; the limit is a client question, default in Q-03).
Acceptance:
- [ ] With the phone in airplane mode, a courier can record 30 outcomes, 18 of them COD with amounts, and each shows as saved on the phone.
- [ ] Nothing in the flow is refused because of a timer expiring within the offline limit in Q-03.
- [ ] After reconnecting, all 30 appear in the manager's view with the amounts unchanged.

### R-024 Day's parcels available before going offline
Statement: The courier's assigned list shall be stored on the phone when the courier is online, so it can be used with no connection.
Source: D-08, D-03 (job 3)
Priority: must
Evidence: inferred from P-04.
Acceptance:
- [ ] After loading while online and then switching to airplane mode, the full list of today's assigned parcels is still readable.
- [ ] The courier is told if the list could not be loaded before going offline (never an empty list that looks like "no parcels").

### R-025 Visible offline and pending state
Statement: The courier flow shall show at all times whether the phone is offline and how many records have not yet reached the server.
Source: D-08, D-12 (trustworthy)
Priority: must
Evidence: inferred from P-04.
Acceptance:
- [ ] Switching airplane mode on shows the offline indicator within 5 seconds.
- [ ] After recording 3 outcomes offline the pending count reads 3; after sync it reads 0.

### R-026 Sync on reconnect and manual sync
Statement: The system shall send pending records automatically when the connection returns, and a courier can start the send by hand; a failed send keeps the record and shows it as pending.
Source: D-08
Priority: must
Evidence: inferred from P-04.
Acceptance:
- [ ] Reconnecting with 5 pending records results in 0 pending within 60 seconds on a normal mobile connection (assumed figure).
- [ ] If the server rejects or the connection drops mid-send, no record is lost and the pending count stays correct.
- [ ] The manual action sends records when automatic send has not.

### R-027 Pending records survive closing the app or restarting the phone
Statement: Pending outcome and cash records shall remain stored on the phone after the browser or app is closed and after a phone restart.
Source: D-08, brief risks (weak internet for couriers)
Priority: must
Evidence: inferred (cheap phones restart or kill apps).
Acceptance:
- [ ] With 5 pending records, closing the browser and reopening shows 5 pending.
- [ ] After a phone restart the same 5 are present and sync succeeds.

### R-028 Conflicting offline records are never silently discarded
Statement: When an offline record conflicts with the server state (for example the parcel was reassigned or already has an outcome), the system shall keep both and show the conflict to the manager.
Source: D-08, D-03 (custody)
Priority: should
Evidence: assumed; P-04 sources do not describe conflicts. Rules in Q-13.
Acceptance:
- [ ] In a test where a parcel is reassigned while courier A is offline and A then records "delivered", the manager sees a conflict item naming both couriers.
- [ ] Neither record is deleted.

### R-029 Correct a mistaken outcome
Statement: A courier or the manager can correct an outcome or amount until the office day is closed (R-041), and the system shall keep the earlier value in history.
Source: D-03 (jobs 3 and 4), U-2
Priority: should
Evidence: inferred; who may correct and for how long is Q-13.
Acceptance:
- [ ] A corrected amount shows the new value in reconciliation and the old value, user and time in history.
- [ ] After day close, a correction is refused unless reopened under R-041.

### R-030 Touch targets for courier actions
Statement: Every tappable control in the courier flow shall have a touch target of at least 48 by 48 dp with at least 8 dp between adjacent targets.
Source: D-12 (clear, big buttons), U-2
Priority: must
Evidence: assumed. Standard cited: Material Design 48dp touch target guidance; WCAG 2.2 SC 2.5.8 (24 by 24 CSS px minimum) is the lower bound. Neither was read in this run; no pattern evidences "big buttons" (02_sources.md). Confirm with accessibility reviewer (Q-09).
Acceptance:
- [ ] Measuring every control on the 4 outcome actions, amount entry and sync in a mockup or build gives 48 by 48 dp or larger.
- [ ] Spacing between adjacent outcome controls measures 8 dp or more.

### R-031 Courier flow usable on a small cheap phone
Statement: The courier flow shall be usable without horizontal scrolling on a 360 px wide screen and shall run in the phone's browser without installing anything, unless Q-11 decides otherwise.
Source: U-2 (cheap Android, small screen), A-06, A-16
Priority: must
Evidence: assumed (360 px width is my proposal for "small"); install question in Q-11.
Acceptance:
- [ ] At 360 px width, all outcome and cash actions are reachable with vertical scrolling only.
- [ ] A new courier can reach the parcel list from the phone's browser by opening a link and signing in, with no install step.

### R-032 Record when the outcome happened
Statement: Each outcome and cash record shall store the time it was entered on the courier's phone and the time it reached the server.
Source: D-08, D-03 (jobs 3, 4)
Priority: should
Evidence: inferred (offline entries arrive hours late; reconciliation and SMS need the true time).
Acceptance:
- [ ] A record made offline at 10:05 and synced at 12:40 shows both times.
- [ ] History and the lookup status time use the entry time, not the sync time.

### R-033 Optional note on a failed outcome
Statement: A courier can add a short free-text note to an absent, refused or wrong address outcome.
Source: D-03 (job 3)
Priority: could
Evidence: inferred from P-03 (optional note).
Acceptance:
- [ ] A note of up to 140 characters (assumed limit) is saved and visible to the manager.
- [ ] Saving the outcome without a note works.

### J4 End-of-day cash reconciliation

### R-034 Expected cash per courier
Statement: The system shall compute, for each courier and day, the expected cash as the sum of collected amounts on parcels the courier marked delivered.
Source: D-03 (job 4), D-05
Priority: must
Evidence: inferred (P-05 treats expected = delivered COD as a hypothesis; the brief does not define it). See Q-13 for part payments.
Acceptance:
- [ ] With 3 test parcels delivered at 100, 250 and 80 collected, expected shows 430.
- [ ] Parcels marked absent, refused or wrong address add 0.

### R-035 Record cash handed in
Statement: An office manager can record the cash each courier handed in for the day.
Source: D-03 (job 4)
Priority: must
Evidence: client said (job).
Acceptance:
- [ ] One amount per courier can be saved and edited until day close.
- [ ] A courier with no recorded hand-in shows as "pending", not as zero.

### R-036 Difference and status per courier
Statement: The system shall show for each courier the difference between handed-in and expected cash and a status of pending, balanced, short or over.
Source: D-03 (job 4 "discrepancies highlighted")
Priority: must
Evidence: inferred from P-05 (adapt, medium; till-based).
Acceptance:
- [ ] Expected 430 and handed in 400 shows short by 30; handed in 450 shows over by 20; equal shows balanced.
- [ ] The status is carried by text as well as colour.

### R-037 Mismatches shown first
Statement: The reconciliation view shall list couriers with short, over or pending status before balanced ones.
Source: D-03 (job 4), D-04 (under 30 minutes), D-12
Priority: must
Evidence: inferred from P-05.
Acceptance:
- [ ] With 8 couriers where 2 are short and 1 is pending, those 3 are listed above the 5 balanced.
- [ ] A day with every courier balanced is shown as complete without scanning the list.

### R-038 Office total
Statement: The system shall show the office's total expected, total handed in and total difference for the day.
Source: D-03 (job 4 "per courier and per office")
Priority: must
Evidence: client said.
Acceptance:
- [ ] Office totals equal the sum of the courier rows in a 8-courier test.
- [ ] Totals update after a correction under R-029.

### R-039 Unsynced courier records flagged in reconciliation
Statement: The reconciliation shall flag any courier whose phone still has pending records and any parcels out with a courier without an outcome.
Source: D-08, D-03 (jobs 3, 4)
Priority: must
Evidence: inferred (an offline courier would otherwise look short).
Acceptance:
- [ ] A courier with 2 unsynced records is flagged and cannot show as "balanced" on incomplete data.
- [ ] A parcel assigned and not completed appears in an "no outcome yet" list for that courier.

### R-040 Drill down from difference to parcels
Statement: An office manager can open a courier's difference and see the parcels and amounts behind the expected figure.
Source: D-03 (job 4), D-04
Priority: should
Evidence: inferred (P-05's own hypothesis; no source shows it).
Acceptance:
- [ ] From a courier row, the list of delivered COD parcels shows amounts summing to the expected figure.
- [ ] Parcels with a difference under R-021 are marked.

### R-041 Close the office day with audited reopen
Statement: An office manager can close the day's reconciliation, after which figures cannot change, and a reopen is possible only with a reason and is recorded.
Source: D-03 (job 4), D-04
Priority: should
Evidence: inferred from P-05 (Toast reopen); authority in Q-13.
Acceptance:
- [ ] After close, editing a courier's amount is refused.
- [ ] A reopen shows user, time and reason in history.

### R-042 Empty COD day
Statement: When no COD parcel was delivered for a courier or office, the reconciliation shall show expected 0 and allow closing.
Source: D-03 (job 4)
Priority: should
Evidence: inferred (empty state).
Acceptance:
- [ ] A courier with only non-COD deliveries shows expected 0 and status balanced when hand-in is 0.
- [ ] No error appears on an office with zero COD parcels.

### R-043 Reconciliation time target
Statement: An office manager can complete the evening reconciliation for the busiest office (about 350 parcels, about 60% COD) in under 30 minutes.
Source: D-04
Priority: must
Evidence: client said (target); test method is mine.
Acceptance:
- [ ] A timed run with seeded data of 350 parcels, 8 couriers and 3 deliberate mismatches, by a manager unfamiliar with the data, finishes in under 30 minutes.
- [ ] The 3 seeded mismatches are all found and identified to the parcel.

### J5 Where is parcel X

### R-044 Look up a parcel by identifier
Statement: A clerk can enter a parcel identifier and see the parcel's current status within 10 seconds from starting the search.
Source: D-03 (job 5 "under 10 seconds")
Priority: must
Evidence: low (brief only; P-01 is low and rests on a customer-facing page; the 10 s target is untested).
Acceptance:
- [ ] In a timed test of 10 lookups by a clerk with 1 hour of training, all 10 show the status in 10 seconds or less, counted from the start of the search.
- [ ] A lookup of an existing parcel from any screen of the clerk's role needs no more than one search entry and one confirm action.

### R-045 Lookup result shows status, holder and last update
Statement: The lookup result shall show current status, who currently holds the parcel (office, courier or hub), and the time of the last update.
Source: D-03 (job 5), D-03 (custody)
Priority: must
Evidence: low; inferred.
Acceptance:
- [ ] For a parcel assigned to a courier and not yet completed, the result names that courier.
- [ ] For a delivered parcel, the result shows the delivery time.

### R-046 Lookup by recipient phone or name
Statement: A clerk can find a parcel by recipient phone number or by sender or recipient name when the identifier is not known, and the system shall show a short list of matches.
Source: D-03 (job 5), U-1 ("answer where is my parcel calls")
Priority: should
Evidence: inferred (a calling customer may not have the identifier; no research supports this; see C-04). Subject to R-058.
Acceptance:
- [ ] Searching a recipient phone that exists on 2 parcels shows both.
- [ ] A search by Arabic name and by Latin spelling of the same stored name each find the parcel when entered as stored (see R-070).
- [ ] The result list shows no recipient phone to a role not permitted by R-058.

### R-047 Status history
Statement: A clerk or manager can see a parcel's status history with each change, who made it and when.
Source: D-03 (jobs 3 and 5; custody pain)
Priority: should
Evidence: low; inferred.
Acceptance:
- [ ] A parcel with registration, assignment and delivery shows 3 history lines with user and time.
- [ ] History lines are not editable.

### R-048 No match found
Statement: When a lookup finds nothing, the system shall say that no parcel matches, show what was searched, and not show a closest guess as if it were a match.
Source: D-03 (job 5)
Priority: should
Evidence: low; inferred (unspoken state).
Acceptance:
- [ ] Searching an identifier that does not exist shows a no-match message that repeats the entered text.
- [ ] No other parcel's details are shown on a no-match result.

### R-049 Lookup scope across offices
Statement: A clerk can look up a parcel registered at another office, seeing status and holder, subject to the visibility rules in R-058 and the decision in Q-15.
Source: D-03 (job 5), D-10
Priority: should
Evidence: low; assumed scope, see Q-15 (the brief does not say whether lookup covers the network).
Acceptance:
- [ ] The outcome of a search for a parcel registered at another office follows the rule agreed in Q-15 and is tested for one parcel from each case.
- [ ] No recipient phone appears in any cross-office result unless R-058 allows it.

### Custody and handover

### R-050 Record every change of custody
Statement: The system shall record each change of who holds a parcel (hub to office, office to courier, courier to office on return, courier to recipient) with from, to, person responsible and time.
Source: D-03, D-04 (parcels lost in handover are the main pain)
Priority: must
Evidence: low; inferred from P-08 (provisional, low) and the client's stated pain. Actual current handover steps unknown: Q-06.
Acceptance:
- [ ] A parcel taken through hub receipt, assignment, delivery shows one custody entry per change, each with from, to, person and time.
- [ ] The parcel's current holder in lookup (R-045) equals the "to" of the latest custody entry.

### R-051 Check parcels received from the hub
Statement: When a batch arrives from the hub, the office shall record what was received and compare it with what was expected, so that a missing or extra parcel is found at receipt.
Source: D-03, D-04
Priority: must
Evidence: low; inferred from P-08 (provisional). Whether an expected list or hub manifest exists is unknown (A-08, Q-05, Q-06).
Acceptance:
- [ ] If the expected count is 50 and 48 are received, the system creates a short-by-2 exception (R-054) before the batch is closed.
- [ ] If the received count equals the expected count and every item matches, no exception is created.
- [ ] The check can be completed by the clerk without the manager.

### R-052 Check parcels handed to a courier
Statement: When a manager or clerk hands assigned parcels to a courier, the courier's confirmation of what was received shall be compared with what was assigned, and a mismatch shall create an exception.
Source: D-03 (jobs 1 and 2), D-04
Priority: must
Evidence: low; inferred from P-08 (provisional).
Acceptance:
- [ ] A courier assigned 30 parcels who confirms 29 triggers a short-by-1 exception naming the missing parcel.
- [ ] A matching confirmation leaves the parcels with status "out for delivery" (Q-14) and creates no exception.
- [ ] A parcel not confirmed by the courier cannot appear as "out for delivery".

### R-053 Check undelivered parcels returned by couriers
Statement: At end of day, parcels a courier did not deliver shall be checked back into the office against the courier's outcomes, and any parcel neither delivered nor returned shall be raised as an exception.
Source: D-03, D-04
Priority: must
Evidence: low; inferred from P-08 (provisional).
Acceptance:
- [ ] A courier with 30 parcels, 24 delivered and 6 not delivered who returns 5 triggers an exception for the 1 missing parcel.
- [ ] Parcels returned are shown as held by the office with a custody entry.

### R-054 Exception names the parcels and the responsible person
Statement: A custody exception shall list the missing or extra parcels, the step where the count differed, and the person who last held them, and shall stay open until resolved.
Source: D-03, D-04
Priority: must
Evidence: low; inferred from P-08.
Acceptance:
- [ ] An exception record shows parcel identifiers (not only a count), the step, the last holder and time raised.
- [ ] An exception cannot be closed without a resolution value (found, confirmed lost, other with note).

### R-055 Manager sees open custody exceptions
Statement: An office manager can see all open custody exceptions of their office, with how long each has been open.
Source: D-03, U-3 ("see the day's problems")
Priority: should
Evidence: low; inferred. Follow-up rules beyond resolution are not in scope (no research, brief only).
Acceptance:
- [ ] With 3 open exceptions created on different days, all 3 are listed with their age in days.
- [ ] A resolved exception leaves the open list.

### R-056 Count confirmed-lost parcels
Statement: The system shall store every "confirmed lost" resolution with its office and date, and an office manager shall see the number confirmed lost this month for their own office. A view listing all 14 offices is DEFERRED (not in the trial screens): it belongs to the head-office finance role, whose cross-office view is out of scope (U-4, D-02), and the baseline needed to read it is unanswered (Q-20). [Fix round 1: narrowed and deferred in part, source C-13.]
Source: D-04, C-13
Priority: must (stored data and own-office count); the 14-office view is deferred, not dropped
Evidence: client said (target); inferred (role split from D-02 and the out-of-scope list); baseline unknown, Q-20.
Acceptance:
- [ ] After resolving 2 test exceptions as confirmed lost in one month, the manager of that office sees 2 for that month and no other office's figure.
- [ ] Each stored confirmed-lost record carries office and date, so a per-office monthly count over all 14 offices can be produced from the data later without re-entry (checked by querying a seeded test set of 3 offices).

### R-057 Checks work by counting when no scanner exists
Statement: Each custody check shall be possible by manual count and manual confirmation of listed parcels, without requiring a barcode scanner or camera.
Source: D-03, D-14 (limited budget), A-08
Priority: should
Evidence: low; assumed because scanning hardware is not mentioned in the brief (Q-05).
Acceptance:
- [ ] A hub receipt and a courier handover can be completed using only tick-off of listed parcels and a typed count.
- [ ] The same exception is raised in manual and scanned modes for the same shortage.

### Privacy and access

### R-058 Role-based visibility of recipient phone numbers
Statement: The system shall show the recipient phone number only to the roles that need it, according to the role matrix agreed in Q-07, and show nothing or a masked value to other roles, in every screen, list, search result and print.
Source: D-10, A-15
Priority: must
Evidence: brief only, no research (C-07). Role matrix is unresolved: Q-07.
Acceptance:
- [ ] For each role in the agreed matrix (clerk, courier, manager, finance), opening parcel detail, a list and a search result shows the phone exactly as the matrix says (shown or masked).
- [ ] A user from a role without permission cannot get the number by lookup, history or by printing a label.

### R-059 Courier sees phone only for own assigned parcels
Statement: A courier can see a recipient phone number only for parcels currently assigned to them.
Source: D-10 ("only see what they need"), D-03 (job 3)
Priority: must
Evidence: inferred (couriers plausibly need to call recipients; brief does not say so); confirm in Q-07.
Acceptance:
- [ ] A courier sees the phone on an assigned parcel and sees none for a parcel assigned to another courier.
- [ ] After reassignment (R-015) the first courier no longer sees that number after the next sync.

### R-060 Permission-denied state
Statement: When a user opens a screen or record their role may not use, the system shall say they do not have access, name who to ask (their office manager), and show no data from it.
Source: D-10, D-02
Priority: should
Evidence: brief only, no research; inferred.
Acceptance:
- [ ] A courier opening a manager function sees an access message and no data.
- [ ] The message is shown in the user's chosen language.

### R-061 Staff see only their own office's data
Statement: Clerks, couriers and managers shall see parcel and cash data of their own office only, except as decided for lookup in Q-15.
Source: D-10
Priority: should
Evidence: inferred from "staff should only see what they need" (D-10); not stated by the client in these words.
Acceptance:
- [ ] A clerk at office A cannot open the reconciliation or parcel list of office B.
- [ ] Lookup exceptions follow Q-15 exactly.

### R-062 Individual sign-in on shared PCs
Statement: Every action shall be tied to a named signed-in user. A signed-in session of an office role (clerk, manager, finance) on a shared office PC shall end after inactivity, but only after a warning that names the time left and offers a one-action way to stay signed in; unsaved typed data shall survive the sign-out. Couriers are excluded from the inactivity rule (R-084). [Fix round 1: rewritten to resolve the conflict with R-023, source C-07, A11Y-05.]
Source: D-11 (shared PCs), D-10, D-03 (custody: "person responsible"); C-07, A11Y-05 (warning and extend, inferred from the finding, not from the brief)
Priority: should
Evidence: inferred; the inactivity period of 15 minutes and the warning lead time of 2 minutes are assumed (Q-16, Q-22).
Acceptance:
- [ ] Each history line carries a user name, not a shared office account.
- [ ] After 15 minutes without activity an office user sees a warning at least 2 minutes before sign-out, with a control that restarts the 15 minutes in one action.
- [ ] If the warning is ignored, the next action requires signing in again, and data typed in an open registration form is restored after sign-in.
- [ ] The same warning-and-extend behaviour applies in Arabic and English.

### SMS status notifications

### R-063 SMS on listed status changes
Statement: The system shall queue one SMS to the recipient (and to the sender where Q-08 says so) when a parcel changes to a status in the notification list agreed in Q-08.
Source: D-01, D-05
Priority: must
Evidence: brief only, no research (C-07). Provider (A-03), language (A-18) and wording are out of this slice.
Acceptance:
- [ ] For each status in the Q-08 list, changing a test parcel to that status queues exactly one SMS for the right phone number.
- [ ] Changing a parcel to a status not in the list queues no SMS.

### R-064 No duplicate SMS after sync or correction
Statement: The system shall not send a second SMS for the same status change when an offline record syncs more than once or the manager repeats a step.
Source: D-05, D-08
Priority: must
Evidence: inferred (offline replay risk).
Acceptance:
- [ ] Syncing the same pending record twice produces one SMS.
- [ ] A corrected outcome (R-029) produces a new SMS only if the status changed to a listed status.

### R-065 SMS for offline outcomes follows sync
Statement: For an outcome recorded offline, the SMS shall be queued when the record reaches the server, not at the courier's entry time.
Source: D-05, D-08
Priority: should
Evidence: inferred.
Acceptance:
- [ ] No SMS is queued while the courier's phone is offline for that record.
- [ ] After sync the SMS is queued once (see R-064).

### R-066 SMS failure is visible
Statement: When an SMS cannot be sent, the system shall record the failure against the parcel and let a clerk or manager see it.
Source: D-05, D-01
Priority: should
Evidence: brief only, no research; inferred.
Acceptance:
- [ ] A forced failure shows "SMS not sent" on the parcel record with time.
- [ ] A later retry that succeeds updates the mark.

### Language and direction

### R-067 Arabic and English for every in-scope role
Statement: Each user can use the product in Arabic or English, choose the language, and have the choice remembered at the next sign-in.
Source: D-09, A-07
Priority: must
Evidence: client said (D-09).
Acceptance:
- [ ] A user switches language and signs in again to find the same language selected.
- [ ] Every screen used in J1 to J5 is reachable in both languages.

### R-068 Right-to-left layout for Arabic
Statement: In Arabic the layout shall read right to left, with direction-sensitive elements mirrored, and parcel identifiers, amounts and phone numbers kept readable left to right inside Arabic text; digit style follows Q-02.
Source: D-09
Priority: must
Evidence: client said (RTL required); rules inferred from P-06 (provisional, mostly search summaries; see C-03).
Acceptance:
- [ ] In Arabic, the main flow progression and list alignment read from right to left in all J1 to J5 screens.
- [ ] A parcel identifier and a phone number inside an Arabic sentence display in correct left-to-right order.
- [ ] Switching back to English restores left-to-right on the same screens.

### R-069 No untranslated or mixed text
Statement: Every interface text shall exist in both languages; no screen shows a missing-translation placeholder or the wrong language for the chosen setting.
Source: D-09
Priority: must
Evidence: client said (both required).
Acceptance:
- [ ] A review of all J1 to J5 screens in each language finds 0 missing or placeholder texts.
- [ ] Error and empty-state messages from R-009, R-016, R-048 and R-060 exist in both languages.

### R-070 Arabic and Latin data entry, search and label
Statement: The system shall accept, store, search and print names and addresses in Arabic script and in Latin script.
Source: D-09, D-03 (jobs 1 and 5)
Priority: should
Evidence: low; inferred (registrations will contain both). Label rendering depends on printer, Q-04.
Acceptance:
- [ ] A parcel registered with an Arabic recipient name and address is found by lookup typed in Arabic and prints legibly on the label (checked on the actual printer).
- [ ] A parcel with a Latin name is found with a lookup in Latin script.

### Non-functional

### R-071 Browser support on office PCs, nothing to install
Statement: The office functions (J1, J2, J4, J5) shall run in a modern browser on the old shared office PCs with nothing to install, on the browser list agreed in Q-10.
Source: D-11, A-13
Priority: must
Evidence: client said (D-11); browser list is an open question.
Acceptance:
- [ ] The core flows complete on the oldest PC model supplied by the client with the agreed browser.
- [ ] No installer, plug-in or extension is required to use or to print (print: see R-005).

### R-072 Responsiveness on old PCs
Statement: On an old office PC, a screen of the core slice shall be usable within 3 seconds of navigation on a normal office connection, 95% of the time.
Source: D-11, D-12 (fast)
Priority: should
Evidence: assumed (the 3 s / 95% figures are my proposal); see Q-16.
Acceptance:
- [ ] Measured on the oldest available PC, 20 navigations to the parcel list give at least 19 usable within 3 seconds.
- [ ] Figures are measured and reported, not estimated.

### R-073 Readable contrast and sizing
Statement: Text and controls shall meet a contrast ratio of at least 4.5:1 for body text and 3:1 for large text and control boundaries, including on brand green and orange.
Source: D-09 (brand), D-12 (clear)
Priority: should
Evidence: assumed (WCAG 2.2 AA values; the brief gives no accessibility level). Confirm with the accessibility reviewer.
Acceptance:
- [ ] Measured contrast of body text on each brand background is 4.5:1 or higher.
- [ ] Orange is not the only carrier of a status or error meaning.

### R-074 Brand colours
Statement: The product shall use deep green and orange as the brand colours.
Source: D-09
Priority: could
Evidence: client said.
Acceptance:
- [ ] Deep green and orange appear in the interface brand elements on desktop and phone views.
- [ ] Neither colour breaks R-073.

### R-075 Calm screens, no dashboards with charts
Statement: The core-slice screens shall contain no charts, and the manager's day view shall show counts and lists only.
Source: D-12
Priority: should
Evidence: client said (dislikes busy dashboards with many charts).
Acceptance:
- [ ] A review of all J1 to J5 screens finds 0 charts.
- [ ] Each screen in the courier flow offers one primary action, checked by listing actions per screen.

### R-076 New clerk productive after one hour
Statement: A new clerk with 1 hour of training can register a parcel, print a label and answer a lookup without help.
Source: D-04
Priority: must
Evidence: client said (target); test method is mine.
Acceptance:
- [ ] 3 clerks with no prior use of the system, after 1 hour of training, each complete 5 registrations with labels and 5 lookups without asking for help (sample size assumed).
- [ ] Errors that stop the task (requiring help) are counted and reported.

### Tracking statuses (cross-cutting)

### R-077 Closed list of tracking statuses
Statement: A parcel shall hold exactly one status from a closed list at any time, and each change shall be recorded in history; the list is set in Q-14.
Source: D-05 (tracking statuses), D-03
Priority: must
Evidence: client said (must-have); the list of statuses is open (Q-14).
Acceptance:
- [ ] Every parcel in a test of 20 parcels shows exactly one status from the list at all times.
- [ ] A status outside the list cannot be saved.
- [ ] The status after each action in R-005, R-013, R-019 and R-053 matches the Q-14 table.

### Added in fix round 1

### R-078 Custody checks start with nothing confirmed
Statement: Every custody check (hub receipt R-051, courier handover R-052, courier return R-053) shall open with no parcel marked as received or confirmed and a confirmed count of 0 of N, so that a parcel counts as confirmed only after a deliberate act by the person counting.
Source: C-04, W-105; serves D-03 and D-04 (lost parcels in handover are the main pain; R-052 intent)
Priority: must
Evidence: inferred from the finding (a pre-confirmed check cannot detect a missing parcel); W-105 observed it in the courier receive screen.
Acceptance:
- [ ] Opening a check list of 5 parcels shows 0 of 5 confirmed and a confirm action that cannot complete the check while the count differs from N without raising an exception (R-054).
- [ ] Confirming with 4 of 5 ticked creates a short-by-1 exception naming the unticked parcel.
- [ ] Confirming with 0 of 5 ticked is not treated as all received.
- [ ] The same holds for each of the three checks (hub, handover, return).

### R-079 No hidden pre-filled cash amount
Statement: The system shall not record a collected amount, or an outcome, that the courier has not entered or confirmed by a deliberate act; no outcome and no amount shall be pre-selected or pre-filled in a form where a single tap on save would record money.
Source: C-08; serves D-03 (job 3), D-05 (COD reconciliation), R-020
Priority: must
Evidence: inferred from the finding and R-020 ("what the courier confirmed"); about 60% of parcels are COD (brief context).
Acceptance:
- [ ] Opening the outcome form for a COD parcel shows no outcome selected, and saving at once is refused with a message asking for an outcome.
- [ ] After "delivered" is chosen on a COD parcel, saving without the courier entering or explicitly confirming the amount is refused; the saved amount equals what the courier typed or confirmed.
- [ ] The expected amount, if shown, is labelled as the expected amount and is readable at the courier flow's body size (R-030 context).

### R-080 A pending courier is not a shortage
Statement: In reconciliation, a courier with no recorded hand-in shall show as "not yet handed in" with no difference figure, shall not be counted in any short total, and the office totals shall state short and over separately and show what was left out as pending.
Source: C-06, W-58, W-55; serves D-03 (job 4 "discrepancies highlighted"), R-035, R-036, R-038
Priority: must
Evidence: inferred from the finding and R-035 ("pending, not zero"); observed in the prototype by W-58.
Acceptance:
- [ ] With 3 couriers (short 50, over 30, pending with 400 expected) the office view shows short 50, over 30 and 1 pending, not a net of 420 and not a difference for the pending courier.
- [ ] Entering the pending courier's hand-in moves them out of pending and updates the totals.
- [ ] No courier row shows a difference figure of 0 or a negative number while status is pending.

### R-081 Manager can look up a parcel from any screen
Statement: An office manager can look up a parcel by identifier from any screen of the manager's role, with the same speed target and result as the clerk lookup (R-044, R-045).
Source: C-09; serves D-03 (job 5 "where is parcel X", under 10 seconds), D-04 (custody)
Priority: should
Evidence: inferred (the manager resolves exceptions and cash differences and must trace the last holder); R-044 names the clerk only.
Acceptance:
- [ ] From each manager screen (assignment, courier overview, reconciliation, exceptions) a lookup by identifier needs no more than one search entry and one confirm action and shows status within 10 seconds.
- [ ] The result follows the visibility rules in R-058 and R-061.

### R-082 Per-courier load shown when assigning
Statement: When assigning parcels, an office manager shall see for each courier the number of parcels already assigned today, before choosing the courier.
Source: C-10, P-02 (verdict asked for a per-courier load count); serves D-03 (job 2 "know who has what"), R-013, R-014
Priority: should
Evidence: inferred from P-02 (adapt, medium; map dispatcher tools) and the finding.
Acceptance:
- [ ] With courier A holding 12 and courier B holding 30, the courier choice shows 12 and 30 before any parcel is assigned.
- [ ] After assigning 5 parcels to A the shown load for A reads 17 without leaving the assignment step.

### R-083 Parcel identifiers open the parcel where lookup applies
Statement: Wherever a parcel identifier is shown to a role that may look parcels up, selecting the identifier shall open that parcel's status and history (R-045, R-047).
Source: C-09; serves D-03 (job 5), D-04
Priority: should
Evidence: inferred from the finding (identifiers shown as plain text on assignment, courier overview, reconciliation and exception screens).
Acceptance:
- [ ] On every list or detail that shows an identifier to a clerk or manager, selecting it opens the parcel record in one action (checked on each screen in a review).
- [ ] For a role without lookup permission the identifier is not a link and no data is revealed (R-058, R-060).

### R-084 Couriers are never signed out with unsent work
Statement: A courier's session shall not end through inactivity while the phone holds records not yet sent to the server (R-025, R-027), and signing in again shall not be needed to continue recording or to send those records; when the phone is offline, a courier whose day's list is already stored can keep working.
Source: C-07, A11Y-05; D-08 (offline for a few hours), R-023
Priority: must
Evidence: inferred from D-08 and the finding. The security rule for couriers after all work is sent is not in the brief: Q-22.
Acceptance:
- [ ] A courier with 3 pending records, idle for 30 minutes on a phone in airplane mode, can record the next outcome without signing in.
- [ ] After reconnecting, the 3 pending records reach the server without a new sign-in.
- [ ] A courier with 0 pending records may be signed out only as Q-22 decides, and is told before it happens.
- [ ] A pending record is never deleted by a sign-out.

## Ambiguity log
Q-01 | Pricing (D-13, A-10, OPEN): simple weight bands and three zones, or configurable rules (up to ten customer types, discounts, fuel surcharge, COD fees)? The client gave both. | Changes scope heavily; affects price shown at registration and the zone list. | v1 = weight bands and three zones; configurable rules deferred as could-priority. Price table is edited by an administrator outside this slice. | blocks: R-001, R-004 (and any later pricing requirement)
Q-02 | Arabic digit style (Arabic-Indic or Western digits) in UI, labels and SMS, and the expected phone number format. | Affects RTL display, label printing, search and phone validation. | Western digits (0-9) in all places until the client says otherwise; phone format per country, to be confirmed. | blocks: R-009, R-068
Q-03 | Offline limit for couriers (A-14): how long, and may it exceed one working day? | Sets how much a phone stores and how long a courier can work with no data. | One working day (up to 12 hours), no expiry timer inside that. | blocks: R-023, R-024, R-027
Q-04 | Label size and printer model (A-04): which printer, paper size, can it print Arabic text and a code, and is the recipient phone printed? | Decides label content, printing from a browser with nothing to install, and Arabic rendering. | Standard office or thermal label printer reachable from the PC's browser; label shows identifier, name, address, COD amount; no phone printed. | blocks: R-005, R-006, R-070
Q-05 | Hub feed, barcodes and scanners (A-08): does the hub send a manifest or expected parcel list, are there barcodes, are there scanners or phone cameras at offices? | Decides whether receipt checks compare against an electronic expected list or a manual count. | No hub feed; parcels entered at the office; manual count and tick-off; barcode optional later. | blocks: R-003, R-006, R-051, R-057
Q-06 | How custody changes today (not stated): who counts at the hub, at the office and at courier pickup; is there a paper manifest; who signs; what happens when a count is wrong; how many parcels are lost per month now? | Handover is the client's main pain (D-03); P-08 is provisional and low confidence; baseline needed to test "lost parcels halved". | Three checks as in R-051 to R-053, by count and tick-off; baseline measured from the first month of use. | blocks: R-050, R-051, R-052, R-053, R-056
Q-07 | Role-to-phone-number matrix (A-15): which roles see the recipient phone in full, masked or not at all? | D-10 requires "only what they need"; wrong rules expose personal data. | Clerk and manager: full for their office; courier: only own assigned parcels today; finance: masked or none. | blocks: R-046, R-049, R-058, R-059
Q-08 | SMS: which status changes trigger a message, to whom (recipient, sender or both), and in which language (A-18); provider (A-03)? | Defines R-063 tests; provider may limit Arabic or delivery receipts. | Trigger on: parcel received at office, out for delivery, delivered, absent, refused, wrong address; to recipient; language Arabic with English fallback. Wording and provider are outside this slice. | blocks: R-063, R-064, R-065, R-066
Q-09 | Touch-target and accessibility level: is Material 48dp / WCAG 2.2 AA the intended standard? | The brief has no accessibility level; D-12 says only "big buttons". | 48 by 48 dp for courier controls (Material), WCAG 2.2 AA otherwise; marked assumed until the accessibility reviewer confirms. | blocks: R-030, R-073
Q-10 | Which browsers and versions count as "modern" on the old PCs (A-13)? | Defines the test matrix and may exclude the oldest PCs. | Current and previous version of Chrome, Edge, Firefox; to be checked on the oldest PC. | blocks: R-071, R-072
Q-11 | Courier phones: own or company (A-06), and can anything be installed (A-16)? | If installs are impossible the offline flow must run in the browser only. | Browser-based, no install, saved to the home screen is optional. | blocks: R-031, R-023
Q-12 | Data-retention period (A-05) for parcel, phone and cash records. | May require deleting or keeping data; not specified in any requirement. | None assumed; no requirement written until the client answers. | blocks: none yet (affects R-058 later)
Q-13 | Who may correct an outcome or amount, reopen a closed day, override a COD gate, and how part payments and sync conflicts are handled? | Cash integrity and custody; P-03, P-05, P-04 give only vendor examples. | Manager only for overrides and reopen, each with a reason and a history line; part payments are saved as a difference under R-021; conflicts shown to the manager. | blocks: R-021, R-022, R-028, R-029, R-034, R-041
Q-14 | Exact list of tracking statuses and the action that moves a parcel to each. | D-05 requires tracking statuses but the brief gives only the outcomes. | registered, received at office, assigned, out for delivery, delivered, absent, refused, wrong address, returned to office, lost. | blocks: R-052, R-063, R-077
Q-15 | Lookup scope: may a clerk find parcels from other offices, and what may they see? | Affects "where is parcel X" for parcels in transit between offices and D-10. | Any clerk finds any parcel in the network by identifier, sees status and holder only; full detail for own office only. | blocks: R-049, R-061
Q-16 | Numeric targets I proposed (90 s registration, 3 s response, 15 min inactivity, 360 px, 140 characters, 60 s sync): does the client accept these? | They are assumed, not client numbers. | Accept as test targets and measure in QA. | blocks: R-010, R-026, R-031, R-033, R-062, R-072
Q-17 | Do office staff (clerk, manager) also need to work through connection drops, and for how long? Brief states offline for couriers only (D-08). | The brief lists weak office internet as a risk. | Only no data loss and a clear message (R-011); no offline office mode. | blocks: R-011
Q-18 | Currency: which currency is shown for prices, COD amounts and cash in the interface, labels and SMS, and in which form (symbol, code, position in Arabic)? Proposed by the content designer (C-17). | The brief says only "one country"; the prototype's sample data and copy must not decide it. | Currency stays a variable in all copy; sample data labelled "sample" until the client answers. | blocks: R-004, R-020, R-034, R-068 (display)
Q-19 | Who sets up couriers: who creates courier accounts and the office's courier list, who deactivates a courier who leaves, and can a manager do it alone? Proposed by the content designer. | Assignment (R-013, R-016) needs couriers to exist; sign-in and named-user rules (R-062) need accounts. Account setup is not in the brief. | The office manager creates and deactivates courier accounts for their own office; no head-office step. | blocks: R-016, R-018, R-062
Q-20 | Who counts parcels at the hub today, and what is the baseline number of lost parcels per month (network and per office)? (C-03, C-13) | "Lost parcels halved in 6 months" (D-04) cannot be shown without a baseline; the custody checks (R-051 to R-053) are built on a provisional pattern until the real counting practice is known. Supersedes the baseline part of Q-06. | Count by hand at the hub and office; baseline measured from the first month of use and labelled as measured, not as the client's figure. | blocks: R-050, R-051, R-056
Q-21 | OPEN BLOCKER, needs a client decision (C-01): extend Arabic to every J1-J5 screen, or narrow R-067 and R-069 in writing? The trial design has Arabic on S-03, S-16 and S-18 only (3 of 20 screens); J1, J2 and J4 and the courier cash screen have no Arabic. | R-067, R-068 and R-069 are "must" and client said (D-09); as designed they are not met. I have NOT changed R-067 or R-069. Either the design is extended or the client narrows the requirement. | Extend Arabic to every J1-J5 screen (the English copy and layouts exist; the cheaper route per C-01). No narrowing without the client's written word. | blocks: R-067, R-068, R-069, R-070 (and the trial's Arabic claim)
Q-22 | Courier and office session security (C-07, A11Y-05): does the client want any sign-out or local PIN for couriers once all work is sent, and is 15 minutes with a 2-minute warning acceptable for office roles? | Keeps phones safe if lost without locking out an offline courier (D-08) or a clerk mid-registration. | Couriers: no inactivity sign-out while records are pending; with none pending, sign-out after the phone is closed or a client-set limit, with warning. Office: 15 minutes, 2-minute warning, one-action extend. | blocks: R-062, R-084

## Coverage check
Jobs in brief: 5, jobs with at least one requirement: 5 (J1: R-001 to R-011; J2: R-012 to R-017; J3: R-018 to R-033; J4: R-034 to R-043; J5: R-044 to R-049).
Must-have list in brief: 6 (registration, tracking statuses, courier assignment, courier mobile outcome entry, COD reconciliation, SMS status notifications); covered: 6 (R-001; R-077; R-013; R-019/R-023; R-034 to R-038; R-063).
Total requirements: 84 (R-001 to R-084; fix round 1 added R-078 to R-084, 7 new; changed R-020, R-056, R-062). By priority: must 49, should 32, could 3 (49+32+3=84), counted by search after writing. Open questions: 22 (Q-01 to Q-22; Q-18 to Q-22 added in fix round 1; Q-21 is an OPEN BLOCKER for the client).
New requirements trace to critique findings C-04, C-06, C-07, C-08, C-09, C-10 and W-105, W-58, A11Y-05, and to D-03, D-04, D-05, D-08.
Cross-cutting requirements outside J1 to J5 (custody R-050 to R-057, privacy R-058 to R-062, SMS R-063 to R-066, language R-067 to R-070, non-functional R-071 to R-076, statuses R-077) trace to D-03, D-05, D-08 to D-12 and the brief constraints.
Requirements without a Source line: 0. Musts with fewer than 2 acceptance checks: 0 (checked by counting).
