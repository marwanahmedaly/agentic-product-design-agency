# P-04 Offline queue with a visible state and manual sync
Problem it solves: Courier keeps recording outcomes for a few hours without internet (D-08, A-14, U-2).
Examples:
- https://support.route4me.com/mobile-app-offline-mode/ (Route4Me; open the route while online so it is stored on the phone; a slashed-cloud icon shows connection loss; status updates, notes, photos, signatures and barcode scans work offline; uploads automatically on reconnect, with a manual "sync all" on a Pending Data screen; evidence: observed, fetched help page. Conflict handling not described.)
- https://intercom.help/onfleet-4f83d83093ac/en/articles/15254816-complete-a-task (Onfleet "Offline Assist"; default offline window 2 minutes, support can extend to 8 hours; after expiry the app blocks starting or completing tasks until it syncs; evidence: observed, fetched help article)
- https://www.axios.com/2018/04/10/uber-overhauls-its-1523354239 (Uber driver app; reported to let drivers end a ride after losing connection; evidence: reported, from a search summary, article not opened)
Why it seems to work: load the day's work before leaving, queue the writes, show a clear icon, give a manual sync button. (inferred)
Where it fails or costs: Onfleet's offline window shows an expiring window is a real design choice that can block couriers mid-route; our brief says a few hours (A-14). Neither source describes conflicts (two edits to the same parcel) or what happens to cash entries that never sync.
Fit with our brief: D-08, A-01 (budget; offline sync may be costly), A-14, A-16 (install possibility unknown).
Verdict: adopt   Reason: pre-load the assigned parcel list, make every outcome and cash entry a queued record with a pending count, show a persistent offline/pending indicator and a manual sync. Do not copy a short expiry window. Ask the client the real offline limit (A-14).
Confidence: medium (two observed, conflict handling unknown)
