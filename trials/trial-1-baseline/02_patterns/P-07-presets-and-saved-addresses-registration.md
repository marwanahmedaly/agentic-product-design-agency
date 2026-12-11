# P-07 Presets, saved addresses and import to speed registration
Problem it solves: Clerk registers many parcels fast at a shared desk and prints labels (D-03 job 1, U-1, D-04 one-hour training).
Examples:
- https://www.pirateship.com/ (Pirate Ship; saved presets for frequent package types, stored previous addresses, batch printing, spreadsheet import; evidence: observed on the vendor page, includes customer review text. The page does not describe the single-label flow.)
- https://www.shipday.com/ (Shipday; the dispatch description shows orders created by the business and assigned to drivers, but no registration screen; evidence: observed, does not support this pattern beyond confirming nothing more was read)
- Only one real example (Pirate Ship) supports this pattern; a second was not found. This card is PROVISIONAL. Registration requirements must come from the brief and client interview, not from this card.
Why it seems to work: repeat senders and standard parcels need no retyping. (inferred)
Where it fails or costs: I did not observe any actual registration screen, label layout or printer behaviour. ShipStation, Sendcloud and Tookan could not be read (see 02_sources.md). This card is thin. Weight bands/zones (D-13 open) affect what presets must contain.
Fit with our brief: U-1, D-03 job 1, A-04 (label size unknown), A-08 (hub feed unknown), D-13 (pricing open).
Verdict: adapt (provisional)   Reason: repeat senders (saved sender, default zone, weight preset) and batch label print are a design hypothesis (inferred from one marketing page). The earlier idea of importing hub manifests had no source and is removed; hub input depends on A-08. Needs a second look before committing.
Confidence: low (one marketing page, one title-only reference)
