# P-03 Constrained outcome entry with a cash-collection gate
Problem it solves: Courier records delivered / absent / refused / wrong address plus COD amount on a small screen (D-03 job 3, U-2).
Examples:
- https://intercom.help/onfleet-4f83d83093ac/en/articles/15254816-complete-a-task (Onfleet; a "Tap to Complete" action; on failure the driver picks from a fixed reason list (unavailable recipient, refusal, cannot locate, other) with an optional note; organisations can replace the list; evidence: observed, fetched help article)
- https://www.shipday.com/ (Shipday; for cash orders the driver app prompts to collect the amount before the order can be completed; evidence: observed, vendor page)
- https://onfleet.com/driver-app (Onfleet; can require the driver to record collected cash before closing the task; evidence: observed, vendor page)
- Taste reference only, not support for the gate: https://www.uber.com/blog/rewrite-uber-carbon-app/ (Uber; the driver app was rewritten because a catch-all home tab and map overlays grew cluttered; evidence: reported by Uber. It says nothing about button size or cash.)
Why it seems to work: a closed list of reasons gives clean data for the end-of-day report; gating completion on the amount stops forgotten cash entries. (inferred)
Where it fails or costs: none of the sources shows the actual screen layout or touch-target sizes, so "big buttons" is not evidenced here. A hard gate can block a courier who cannot enter the amount (wrong number, partial payment); Onfleet lets a dispatcher force-complete, which is an escape route worth copying.
Fit with our brief: U-2, D-03 job 3, D-12 (Uber driver app liked for clear, big buttons, client said; I found no source on button size). Four outcomes match the brief's list.
Verdict: adopt   Reason: fixed outcome list with COD amount required (prefilled with the expected amount) for delivered parcels; add a manager override for exceptions; keep one primary action per screen and no catch-all home tab.
Confidence: medium (Onfleet and Shipday, both vendor pages, agree on the gate; layout not seen. Uber is not counted as support.)
