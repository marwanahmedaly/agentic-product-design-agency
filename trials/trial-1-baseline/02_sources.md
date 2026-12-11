# Sources and summary (design-researcher, 2026-12-03)
Tools used: built-in browser (mcp__Claude_Browser__*) for Aramex only; WebFetch and WebSearch for the rest. No logins, downloads or workarounds. Many items are "reported via search summary" because the page itself was not opened; labelled per row.

## Limitations (fix round 1)
- No product from the client's region except Aramex. No evidence on low-end Android phones, shared old office PCs, or low-skill clerks; fit to U-1 and U-2 is inferred.
- Most sources are vendor marketing or help pages; none report user outcomes.
- Registration/labels (P-07) and handover (P-08) are provisional.

## No research, brief only (requirements must not cite a pattern for these)
- SMS status notifications (must-have, D-05; provider A-03, language A-18)
- Role-based visibility of recipient phone numbers (D-10, A-15)
- Manager exception handling beyond cash over/short (lost-parcel follow-up, reopen rules)
- Touch-target size (no source; use a platform/accessibility minimum, marked assumed)

## Design questions
Q-a registration + label printing; Q-b many parcels to couriers; Q-c courier outcome, offline, cash; Q-d end-of-day reconciliation; Q-e where-is-parcel lookup under 10 s; Q-f Arabic/RTL.

## Answered / unanswered
- Q-a: weakly answered (P-07, low). No real registration or label flow seen; ShipStation, Sendcloud, Tookan unreadable.
- Q-b: answered (P-02, medium). Both examples are map/dispatcher products.
- Q-c: answered for outcomes, cash gate and offline (P-03, P-04). NOT answered: touch-target size and layout of big buttons (no source seen; Uber source only covers clutter).
- Q-d: answered by analogy (P-05, medium). No courier-specific reconciliation product found; no source on drill-down to parcels.
- Q-e: weakly answered (P-01, low). A real lookup was not run, no timing measured.
- Q-f: answered at guideline level (P-06, medium). Only Aramex observed as a real RTL logistics page; number rendering not checked.
- Not verified: any claim that users prefer a pattern (none cited). Conflict handling for offline sync. Android behaviour of Shopify register features.

## Product visits
Format: URL | what looked at | date | blocked? | label
- https://www.aramex.com/us/en/track/shipments | tracking page text (via browser) | 2026-12-03 | no (WebFetch got 403, browser worked; cookie banner not accepted) | observed
- https://www.aramex.com/ae/ar/track/shipments | Arabic tracking page, dir/lang by script | 2026-12-03 | no | observed
- https://onfleet.com/driver-app | driver app feature page | 2026-12-03 | no | observed
- https://intercom.help/onfleet-4f83d83093ac/en/articles/15254816-complete-a-task | complete task, failure reasons, offline | 2026-12-03 | no | observed
- https://support.onfleet.com/hc/en-us/articles/360023910111-Task-Assignment | assignment | 2026-12-03 | not opened, search summary | reported
- https://www.shipday.com/ | dispatch, COD prompt, tracking link | 2026-12-03 | no | observed
- https://support.route4me.com/mobile-app-offline-mode/ | offline mode | 2026-12-03 | no | observed
- https://help.shopify.com/en/manual/sell-in-person/shopify-pos/cash-register-management/register-sessions-in-shopify-pos | close session | 2026-12-03 | no | observed
- https://help.shopify.com/en/manual/sell-in-person/shopify-pos/cash-tracking | cash tracking page | 2026-12-03 | no, but content was only an index | observed (no detail)
- https://www.shopify.com/blog/balancing-a-cash-drawer | blind counting | 2026-12-03 | not opened, search summary | reported
- https://support.toasttab.com/en/article/Use-Cash-Drawers-New-Experience | close drawer, over/short | 2026-12-03 | no | observed
- https://www.uber.com/blog/rewrite-uber-carbon-app/ | why driver app rewritten | 2026-12-03 | no | observed (reported by Uber)
- https://www.axios.com/2018/04/10/uber-overhauls-its-1523354239 | Uber driver app offline ride end | 2026-12-03 | not opened, search summary | reported
- https://www.pirateship.com/ | label presets, saved addresses, batch | 2026-12-03 | no | observed
- https://design.workday.com/globalization/rtl-and-bidi | RTL rules | 2026-12-03 | fetch 404; search summary used | reported
- https://m1.material.io/usability/bidirectionality.html and https://doc.wikimedia.org/codex/latest/style-guide/bidirectionality.html | RTL rules | 2026-12-03 | not opened, search summary | reported
- https://m1.material.io/usability/bidirectionality.html | fetched directly (supersedes the reported row above) | 2026-12-03 | no | observed
- https://unicommerce.com/everything-ecommerce/why-courier-handover-list-mismatch-happens/ | handover list mismatch | 2026-12-03 | no | observed (vendor page)
- https://www.parceltracker.com/post/using-scan-in-data-to-prove-delivery-quality | scan-in at receipt, short shipment | 2026-12-03 | no | observed (vendor blog)
- https://ifactoryapp.com/industries/delivery-operations-management/short-shipment-quantity-discrepancy-reconciliation | handover signature, reason codes | 2026-12-03 | not opened, search summary | reported
- https://www.tookanapp.com/ | agent app | 2026-12-03 | BLOCKED (certificate mismatch, no content) | none
- https://help.shipstation.com/hc/en-us/articles/360025856212 | batch labels | 2026-12-03 | BLOCKED (403 / connection reset) | none
- https://support.sendcloud.com/hc/en-us/articles/360025000112 | bulk labels | 2026-12-03 | BLOCKED (connection reset) | none
- https://docs.onfleet.com/docs/offline-mode | offline | 2026-12-03 | 404 | none

## Counts
Products with usable content: 8 (Aramex, Uber driver app, Onfleet, Shipday, Route4Me, Shopify POS, Toast POS, Pirate Ship). Famous: Aramex, Uber, Shopify (3). Smaller/niche: Shipday, Route4Me, Pirate Ship. Adjacent (POS cash): Shopify POS, Toast. Pattern cards: 8 (P-01 to P-08; P-07 and P-08 provisional). Additional sources read for P-08 and P-06 are warehouse/vendor pages and a guideline, not counted as products. Q-g (custody handover): weakly answered (P-08, low). Blocked or failed: 4.
Note: Aramex and Uber are the client's liked references (D-12). The Uber source I read does not address big buttons; "big buttons" remains the client's taste statement, not evidence.

## INJECTION?
None seen.
