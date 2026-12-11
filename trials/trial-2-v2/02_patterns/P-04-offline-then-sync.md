# P-04 Keep working offline, sync when back
Problem it solves: Couriers lose data for hours (D-08, A-14).
Examples (all three are from first-round fetch summaries; none was read in the browser this round):
- https://onfleet.com/driver-app  (Onfleet: drivers keep working in dead zones; activity syncs on reconnect. Evidence: reported via fetch summary of the vendor page; page re-opened this round, text not re-read.)
- https://www.track-pod.com/  (Track-POD: driver app works offline and synchronises when the connection returns. Evidence: reported via fetch summary; home page opened in the browser this round for its links only, offline text not re-read.)
- https://www.uber.com/us/en/drive/driver-app/  (Uber: an explicit "You're offline." state. Evidence: reported via fetch summary; never opened in the browser.)
Why it seems to work: The courier never waits for the network; the state is named so the courier knows. (inferred)
Where it fails or costs: None of the three says what the user sees for unsynced items, what happens on conflict, or how long a queue is kept. For cash, an unsynced entry must be visible to the manager as "not yet received", otherwise reconciliation shows false differences (inferred). Track-POD's exceptions page (opened directly) shows a related rule: an option decides whether later driver-app updates may overwrite a back-office correction, which is the conflict case offline sync will meet (observed, vendor page).
Visual note: no offline screen seen in any product; the earlier claim of a calm "not red" offline state was from page text and is withdrawn. Open design question for the ui-designer. (evidence: none)
Screenshot: none; vendor pages read as text.
Fit with our brief (cite U-2, D-08, A-14; 00_strategy.md principle 3, "Works where the people work": couriers on small cheap phones with weak internet, with an offline state, as a stated proof): the offline state is part of the proof.
Verdict: adopt the principle   Reason: offline-first for the courier flow is a client must (D-08). The design must add a visible per-parcel "saved on phone, not sent" mark, which none of the examples describe. The sync UX itself is not adopted from anyone.
Confidence: medium that vendors offer offline modes (3 vendor statements, no independent source); low for any detail.
