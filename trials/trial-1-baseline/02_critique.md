# Critique (research)
Inputs reviewed: 01_brief.md (1), 02_sources.md (1), 02_patterns/ (7 cards, P-01 to P-07). Nothing else read. No INJECTION? items in sources or cards.

## What works
- Labelling is honest. Every card separates observed from reported, and 02_sources.md admits the 4 blocked fetches and the unread pages.
- Cards state where they fail, and verdicts mostly follow from that. P-02, P-05 and P-07 say "adapt", not "adopt".
- P-03 flags that "big buttons" is the client's taste, not evidence. P-04 rejects Onfleet's short offline window. P-05 notes the till-vs-courier mismatch.
- No user-preference claims are made without a source.
- Cards are principles with a stated reason, not copy-recipes.

## Findings
C-01 | MAJOR | whole set vs brief purpose | The brief's core purpose and risk is parcels lost in handover (D-03). No card covers custody handover: scan-in at the hub, office receipt check, courier handover, or exception when counts differ. P-05 covers cash only. | The first success measure (lost parcels down by half) has no research behind it. Requirements would be invented. | Add one card on handover or receiving check, or log it as a known gap with a Q-xx for the client. Do not let requirements assume a pattern.

C-02 | MAJOR | P-07 + 02_sources.md | Registration and label printing is job 1 and rests on one marketing page (Pirate Ship) plus a title-only Onfleet link. That Onfleet URL (.../20676718929684) is not in the 02_sources.md visit list, so it is untraceable. The "consider import" reason is unsupported. Confidence is low. | Job 1 drives the one-hour-training measure. An "adapt" verdict on this evidence is weak. | Fix the source trail. Mark the card "provisional". Try one or two readable sources, or state that requirements for registration come from the brief and interview only.

C-03 | MAJOR | P-06 | Verdict is "adopt", but 3 of the 4 sources are search summaries, Workday returned 404, and Aramex number rendering was not checked. One Wikimedia version is self-contradictory. | "Adopt" overstates what was read. Mirror layout and keeping numbers/phones LTR are widely agreed, but the card should not be a verified rule. | Downgrade to "adopt (provisional)", or read one primary RTL guideline directly. Keep the numeral-style question for the client.

C-04 | MINOR (MAJOR if used as a requirement) | P-01 | The only lookup evidence is a customer-facing page. The 10-second target is untested, and the Shipday example is a recipient tracking page, not a clerk search. Search by phone or name is the card's own addition. | Fine as a design hypothesis, not as "supported by research". | Label phone/name search `inferred` in requirements. Test it in review.

C-05 | MINOR | P-03 | "Adopt" at medium confidence rests on vendor marketing and a help article; the Uber source concerns clutter only and does not support the gate. | Mild verdict inflation. | Keep "adopt", cite Onfleet and Shipday only. Keep Uber as a taste reference.

C-06 | MINOR | whole set, popularity and context bias | 8 products read, none from the client's region. Aramex is the only Arabic/MENA product. Evidence is from dispatcher products and US POS tools, none for low-end Android, shared old PCs, or low-skill clerks. | Fit to U-1 and U-2 is inferred. | State as a limitation in requirements; use Q/A items, not claims.

C-07 | MINOR | whole set, missing topics | No cards on SMS notifications (a must-have), role-based visibility of phone numbers (D-10), or manager exception handling beyond P-05. | Requirements writers may invent these. | Mark them "no research, brief only" in 03_requirements.

C-08 | MINOR | P-05 | "Expected = delivered COD" is inferred from till logic. Drill-down to parcels is the card's own proposal, with no example. Reopen details are from Toast only. | Acceptable if labelled a hypothesis. | Carry as `inferred`.

## Brief questions
- Touch-target size: not a BLOCKER. The missing source is a general standard, not a product pattern. Requirements can cite a platform or accessibility minimum (e.g. Material 48dp, Apple 44pt, WCAG 2.2 target size), marked `assumed` until sourced and confirmed by the accessibility reviewer.
- Registration, labels, lookup: weak coverage is acceptable to start requirements, but not as "supported". Tag requirements for jobs 1 and 5 low-evidence, with Q-xx for label size/printer (A-04) and hub feed (A-08). Fix C-02 in parallel.
- Handover (C-01) is the only gap requirements should not ignore.

## Verdict
fix round needed (MAJOR C-01, C-02, C-03 open; no BLOCKER).
Requirements may start now on P-02 to P-05 (tag `inferred` where cards say so). Registration, lookup and RTL requirements should wait for, or be tagged against, the fixes above.
