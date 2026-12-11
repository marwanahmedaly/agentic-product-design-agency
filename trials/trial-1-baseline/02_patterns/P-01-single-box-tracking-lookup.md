# P-01 Single-box tracking lookup
Problem it solves: "Where is parcel X?" answered fast (D-03, job 5, under 10 seconds).
Examples:
- https://www.aramex.com/us/en/track/shipments (Aramex, page text shows one number field plus one Track action, accepts several numbers separated by space or comma, a separate "Advanced Tracking" link keeps extra filters out of the main path; evidence: observed, 2026-12-03, via browser pane)
- https://www.shipday.com/ (Shipday, vendor page says customers get a live tracking page with SMS notification; this is the recipient-side result view, not a clerk search; evidence: observed on marketing text only)
Why it seems to work: the first screen asks for one thing only; rare options are one click away. (inferred from layout text; not validated with users)
Where it fails or costs: Aramex is a customer-facing page and I could not run a real lookup (no valid number; not tested). It says nothing about phone-number or name search, which a clerk taking a phone call needs (U-1). Shipday evidence is marketing copy.
Fit with our brief: U-1, D-03 job 5, D-12 (Aramex is a client-liked reference, D-12). Customers do not use the system (D-01), so this applies to the clerk's search, not a public page.
Verdict: adapt   Reason (search by phone/name/sender is `inferred`, my own addition with no example; the 10-second target is untested): keep the one-box, one-action entry on the clerk home screen; add search by recipient phone/name and sender because callers rarely know the number. Multi-number paste is useful for batch checks. Keep the advanced filters off the main path.
Confidence: low (one product observed on the lookup side; no measured time)
