# 02_sources.md - Nile Express ERP, TRIAL 2 (SIMULATED client). Owner: design-researcher. Revised in round 1 of 1 (fix round), 2026-12-04

## Summary (one page)
Counts: products=8, pattern cards=9 (P-01..P-09), visual references=5.
Mix: well known = Aramex, DHL, Uber, Square; niche = Bosta, Pirate Ship, Onfleet, Track-POD; adjacent industry = Square (shop till), Uber (ride-hailing) and Track-POD/Onfleet (business delivery fleets, not parcel-courier offices). Uber was never opened in the browser (fetch summary only), so 7 products were actually looked at.
Independent sources per card (products that were opened directly): P-01 3 (Aramex, DHL, Onfleet docs); P-02 2 (Bosta docs and page; Pirate Ship by fetch summary only); P-03 3 (Bosta docs, Track-POD, plus Uber and Onfleet driver-app by fetch summary); P-04 0 opened (3 fetch summaries); P-05 2 (Square help, Bosta docs); P-06 2 (Onfleet, Track-POD); P-07 2 (Aramex, Bosta) plus W3C by fetch summary; P-08 3 (Aramex, DHL, Track-POD); P-09 3 (Bosta docs, Onfleet docs, Track-POD). Nearly all evidence is vendor marketing or vendor documentation; no independent review or teardown was found.
Method: built-in browser. In the first round it opened Aramex EN and AR, DHL, Pirate Ship and Bosta AR; in this round it opened Bosta docs and dashboard page, Onfleet docs and pages, Track-POD pages and Square help articles. Nothing behind a login was opened. Screenshots were looked at but not saved. Numbers given as "measured" were read from the page's computed styles in the browser; numbers marked "estimated" come from looking at the image.

### How each cited URL was obtained
Key: OPEN = loaded in the browser and read or looked at; FETCH = page text returned by a fetch tool in round 1, not looked at in the browser; LINK = link seen on an opened page, target not opened; DEAD = returned 404 or no readable content.
- OPEN: aramex.com/ae/en/track/shipments; aramex.com/ae/ar/track/shipments; dhl.com/gb-en/home/tracking.html; bosta.co/ar-eg/home; bosta.co/ar-eg/dashboard; docs.bosta.co (home, how-to index, get-delivery-status-via-webhook, print-awbs); pirateship.com home (screenshot only); docs.onfleet.com (tasks, state (read to state 3), barcode-scanning, find-recipient, get-single-task-by-shortid); onfleet.com/assignment-and-dispatching; track-pod.com home (links only); track-pod.com/features/exceptions-returns-management/; track-pod.com/courier-software/ (screenshot only); squareup.com help 5152, 8344, 8358.
- FETCH only (claims on cards labelled "fetch summary"): uber.com/us/en/drive/driver-app/; onfleet.com/driver-app (browser load this round, text not re-read); pirateship.com/features; w3.org/International/questions/qa-html-dir; track-pod.com home offline claim.
- LINK only: docs.bosta.co/docs/how-to/format-bosta-address (not opened).
- DEAD, removed from the cards: jobs.lever.co/Bosta/b30d3ba8-... and /66b087d3-... (both 404 now); community.squareup.com .../m-p/820974 (page loaded with no readable text); onfleet.com/dispatch and /delivery-dispatch-software (404); apps.shopify.com/bosta-shipping-app (first round, claimed "observed", did not support the label claim; no longer cited).

### Research questions (RQ), from 01_brief.md and 00_strategy.md
| RQ | Question | Answered? | Cards |
|---|---|---|---|
| RQ1 | How is a "where is my parcel" lookup made fast (T1), also for callers without an ID? | ID lookup yes (public pages). Name/phone: only an API example (Onfleet), no staff screen | P-01 |
| RQ2 | How is registration plus label printing kept short (T2)? | Partly: label sizes (A4, A6) and bulk upload seen in docs/mockups; no real flow | P-02 |
| RQ3 | How does a courier record outcome and COD on a small phone (T3)? | Partly: fixed reason lists seen (Bosta docs, Track-POD image); no courier screen walked | P-03 |
| RQ4 | How do others work offline (D-08)? | Weak: three vendor statements, none opened in the browser; no unsynced state seen | P-04 |
| RQ5 | How is cash reconciled with visible differences (T5)? | Partly: expected then actual, one shop-till product; difference screen not seen | P-05 |
| RQ6 | How are parcels assigned to couriers in bulk (T4)? | Weak: reassign exists; no readable assign screen | P-06 |
| RQ7 | How do Arabic and RTL work in this domain (D-09)? | Yes for mirroring on public pages; numbers/IDs and work screens in Arabic not seen | P-07 |
| RQ8 | How do the liked products look, and why does it feel calm and fast? | Partly: public pages measured; one dense work-screen image (Track-POD) | P-08 |
| RQ9 | How is custody recorded when a parcel moves hub, office, courier, return (C-01)? | Principle yes (documented event trails); hub-receipt check and staff screens not found | P-09 |

### Could not verify
- Any signed-in screen of any product (not attempted; boundaries). Registration forms, courier outcome screens, assign screens, reconciliation and hub-receipt screens are not observed.
- Any hub-receipt check (batch sent versus received) in any product reached. Plainly: not found.
- Uber driver app visuals: nothing seen; text by fetch only.
- Offline states: no screen seen.
- Whether any product handles Arabic parcel IDs, phones and amounts correctly in mixed text.
- Contrast of any brand colour on white (A-52 is for the ui-designer to test; I did not test it).
- No claim that users prefer anything; all "why it works" lines are `inferred`, not validated.

### Not researched (skipped on purpose, critique C-06)
- SMS status notifications (a brief must-have): skipped.
- D-10 role-based privacy of recipient phone numbers: skipped. (Incidentally seen: Bosta's dashboard mockup has a team-permission card with separate switches for Wallet and Finance; not studied.)
- Finance view and cross-office reconciliation and office payout (U-4): skipped.
- Pricing rules (D-13): skipped.
- Route planning suggestions and customer tracking page (nice-to-haves): skipped.

### New questions and assumptions (my range Q-40..Q-44, A-50..A-54; no ids left)
- Q-40 | What exact outcome reasons do couriers need beyond delivered, absent, refused, wrong address (for example "rescheduled")? Needs client. Precedent now exists: Bosta lists 13 forward reasons (customer not at address, changed address, postponed, wants to open parcel, address or phone wrong, not answering, refuses, outside coverage, bad weather and others), https://docs.bosta.co/docs/how-to/get-delivery-status-via-webhook (opened). Too long for a small screen as one menu (inferred).
- Q-41 | Does a courier hold a cash "wallet" balance across days, or is cash handed in daily? The first-round Bosta job-post evidence is dead (404). Bosta's dashboard mockup shows a "Wallet" permission for businesses (opened), which reads as a business's balance, not a courier's (inferred). So there is no precedent for a courier wallet; the client has not said.
- Q-42 | Should the manager see expected cash before counting, or count blind? Square's "hide expected amount" permission was a first-round search summary and is unverified here. Client has not said.
- Q-43 | Label content and size (A-04): one precedent, Bosta offers A4 and A6 (thermal), Arabic or English (https://docs.bosta.co/docs/how-to/print-awbs, opened). Ask the client for a sample label or the printer model.
- Q-44 | Should the lookup accept phone number or sender name, or the parcel ID only? Public pages (Aramex, DHL) accept IDs only (observed). Onfleet's API can find a recipient by name or phone with exact match (observed in docs). P-01 now depends on this answer.
- Custody question, no free id (lead to assign one): Who is accountable for a parcel that the hub says it sent and the office says it did not receive? Needs client. No precedent found.
- A-50 | assumed | REVISED. Clerks look a parcel up by ID, phone number or sender name, because the brief says clerks answer "where is my parcel" calls and callers may have no ID (inferred from U-1). The first-round assumption that "an ID is enough" is withdrawn. Not tested; depends on Q-44.
- A-51 | assumed | A tap plus a confirm summary is acceptable in place of Uber's swipe for couriers on cheap phones (inferred; the swipe itself was never seen).
- A-52 | assumed | Brand orange can be the primary action colour, with separate status colours. Not tested by me; the ui-designer tests it, including contrast. Track-POD shows an orange primary action beside separate pale status pills (observed, a marketing image), which does not validate it.
- A-53 | assumed | Arabic numerals, Latin parcel IDs and amounts will mix in one line; needs a real sample (inferred from W3C guidance).
- A-54 | assumed | Public tracking and vendor pages are a fair proxy for the feel the client likes; staff-tool precedent is thin. Now partly improved by one work-screen image (Track-POD).

## Visit log
Format: URL | what I looked at | date | blocked? | label. Date for all rows: 2026-12-04 (round 1 and this fix round).
| URL | What | Round | Blocked? | Label |
|---|---|---|---|---|
| https://www.aramex.com/us/en/track/track-shipments | Guessed URL | 1 | 404; by fetch 403 Forbidden, not worked around | observed |
| https://www.aramex.com/ae/en/track/shipments | Tracking page EN: screenshot, DOM measures (this round). Cookie banner: Reject All in round 1 | 1 and fix | no | observed, measured |
| https://www.aramex.com/ae/ar/track/shipments | Tracking page AR: mirrored, lang=ar, Kufi-style font | 1 | no | observed |
| https://www.dhl.com/gb-en/home/tracking.html | Tracking page: screenshot, heading and body size (this round). Consent overlay left unanswered | 1 and fix | fetch of same URL timed out; browser worked | observed |
| https://www.dhl.com/gb-en/home/tracking/tracking-express.html?submit=1&tracking-id=1234567890 | Result page by fetch (no real number) | 1 | timed out, no data | observed |
| https://bosta.co/en-eg | English home by fetch | 1 | only the title returned | observed |
| https://bosta.co/ar-eg/home | Arabic home: screenshot and text | 1 | no | observed |
| https://bosta.co/dashboard (redirects to https://bosta.co/ar-eg/dashboard) | Arabic dashboard marketing page: scrolled through mockups of create order, bulk upload, pickup, team permissions | fix | no | observed |
| https://docs.bosta.co/ , /docs/category/how-to , /docs/how-to/get-delivery-status-via-webhook , /docs/how-to/print-awbs | Developer docs: state table, exception reasons, label sizes | fix | no | observed |
| https://docs.bosta.co/docs/how-to/format-bosta-address | Link on index only | fix | not opened | link only |
| https://apps.shopify.com/bosta-shipping-app | Round 1 "listing"; not cited any more | 1 | no | observed (not supporting any card claim) |
| https://jobs.lever.co/Bosta/b30d3ba8-d7de-4b1a-af12-4ce91f5fd24e and .../66b087d3-3a26-4298-af7d-65b95ca05e3a | Round 1 summaries; opened this round | fix | 404 (posts removed) | dead |
| https://www.pirateship.com/ | Home screenshot; cookie popup left unanswered | 1 | no | observed |
| https://www.pirateship.com/features | Label creation features by fetch | 1 | no | reported (fetch summary) |
| https://www.uber.com/us/en/drive/driver-app/ | Driver app page text by fetch | 1 | no | reported (fetch summary) |
| https://onfleet.com/driver-app | Fetch in round 1; browser load and link list in fix round | 1 and fix | no | reported (fetch summary) |
| https://onfleet.com/assignment-and-dispatching | Dispatch page: text and hero screenshot | fix | no (chat widget present, ignored) | observed |
| https://onfleet.com/dispatch ; https://onfleet.com/blog/failed-deliveries/ ; https://onfleet.com/delivery-dispatch-software | Guessed URLs | 1 and fix | 404 | dead |
| https://docs.onfleet.com/reference/tasks , /state , /barcode-scanning , /find-recipient , /get-single-task-by-shortid | API docs: states, scanning, name/phone lookup, assignment history | fix | no | observed |
| https://www.track-pod.com/ | Home: link list | fix | no | observed (links only) |
| https://www.track-pod.com/features/exceptions-returns-management/ | Page text, hero image zoomed, button and heading styles measured | fix | no | observed, measured |
| https://www.track-pod.com/courier-software/ | Hero image only (dispatch table beside phone) | fix | no | observed (low-resolution image) |
| https://squareup.com/help/us/en/article/5152-cash-drawer-management (from /5152) | Setup article | 1 and fix | no | observed (setup only) |
| https://squareup.com/help/us/en/article/8344-start-and-end-a-cash-drawer-session | Session article | fix | no | observed |
| https://squareup.com/help/us/en/article/8358-view-cash-drawer-reports | Reports article | 1 and fix | no | observed |
| https://squareup.com/help/us/en/article/5155 ; https://support.squareup.com/article/7584 | Guessed URLs | 1 | nav only; host did not resolve | observed |
| https://community.squareup.com/t5/Payments-Troubleshooting/Close-Drawer-Missing-Difference-Between-Actual-Vs-Expected-Cash/m-p/820974 | Round 1 summary; opened this round | fix | page returned no readable text | dead (unverified, not cited) |
| https://www.w3.org/International/questions/qa-html-dir | RTL markup guidance | 1 | no | reported (fetch summary) |
| https://m2.material.io/design/usability/bidirectionality.html | Material bidirectionality | 1 | only the title returned | observed |
| Web searches (3) | Square cash drawer; Bosta courier app; Bosta API states (returned no state list) | 1 and fix | no | reported |

Injection check: no page text was addressed to an agent. The only chat-style text was Onfleet's on-page assistant widget ("Hi, I'm Julie, Onfleet's AI assistant..."), a site feature, not an instruction to me; I ignored it. `INJECTION?` items: none.

## Visual references (for the ui-designer; mood and measured values, not a spec; describe, never copy)
Honest limits: all five are marketing or lookup pages or marketing images. None is a signed-in app. None uses the client's deep green. Track-POD uses an orange (about rgb(246,102,4) at the end of its button gradient) but no green; no reference uses both green and orange. I do not know the client's own colour values (the brief gives words), so no brand match is claimed. A-52 is not tested here.

1. **Aramex tracking (EN and AR)** - https://www.aramex.com/ae/en/track/shipments, https://www.aramex.com/ae/ar/track/shipments. Supports calm, fast; the liked reference (D-12).
   - Seen / measured: red rgb(220,41,30) used for the Track button (pill, radius 30px, 114 x 39 px), the heading (35px) and the small "Advanced Tracking" link; input 38px high; body and field text 16px; ground white; 1 filled primary button on the form, plus 2 header pills (Login, Create account). AR page is a true mirror.
   - Inferred: the single filled control is why it feels fast.
   - Borrow: one field, one button, colour kept for the action. Refuse: hero photo above the field; button height of 39px is under our 48px touch target.
2. **DHL tracking** - https://www.dhl.com/gb-en/home/tracking.html. Supports fast, trustworthy.
   - Seen / measured: heading 32px black, body 14px, white page; estimated from the image: yellow header band about 46px, input and dark-red Track button about 40px high, FAQ rows about 42px apart. 1 filled primary button.
   - Inferred: collapsible help below the field keeps the first view to one task.
   - Borrow: help for "number not working" in an accordion below. Refuse: the yellow band as a work-screen model (it competes with status colours).
3. **Bosta Arabic home and dashboard page** - https://bosta.co/ar-eg/home, https://bosta.co/ar-eg/dashboard. Supports trustworthy locally (regional courier).
   - Seen: red wordmark and menu text; right-aligned Arabic headline; in the dashboard mockups, white cards with small corner radius (about 4-8px, estimated), a teal-blue filled button (about the "Confirm" and "Add Member" buttons), option cards with an icon and a label (Deliver, Exchange, Cash Collection, Return: 4 options per card, 1 selected with a teal outline), Latin text in the mockups although the page is Arabic.
   - Inferred: icon plus one word per option is easy to scan.
   - Borrow: option cards with a selected outline for choosing an order type; the same brand in AR and EN. Refuse: hexagon photo crops; English-only work-screen mockups on an Arabic page.
4. **Track-POD exceptions page (orders table and courier phone)** - https://www.track-pod.com/features/exceptions-returns-management/. Supports fast; the one reference with a work screen and with orange. Dense-screen reference 1.
   - Seen / measured: primary button orange gradient rgb(251,159,10) to rgb(246,102,4), 40px high, square corners, 16px text; page heading 37px white on dark; section headings 27px orange on white (Roboto). In the hero image (low resolution): a table of 7 orders with columns Order No, Client, Status; status as a small pill with a dot and a word (green Delivered, yellow Partially, red-orange Not delivered, blue In Progress); row height about 16px in the image (small type); a phone with a reason list and two full-width buttons Cancel (red) and Save (green).
   - Inferred: word plus colour plus dot for status helps status be read without colour alone; the table is dense for our "calm" word.
   - Borrow: status pill with a word; reasons as a list. Refuse: the 16px-row density for shared old PCs and low-skill clerks, and red Cancel beside green Save, which would clash with the client's green.
5. **Track-POD courier dispatch dashboard** - https://www.track-pod.com/courier-software/. Dense-screen reference 2 (dispatch table).
   - Seen (low-resolution hero image only): a laptop with a table of roughly 20 or more rows and about 8 columns, a detail panel on the right, small type, orange tab accents; a phone with the courier's list as stacked cards with status pills. I could not count or read cells.
   - Inferred: the manager's screen can be a table with a side panel, at the cost of the "busy dashboard" the client dislikes (D-12).
   - Borrow: the pairing of a manager table and the courier's own list. Refuse: this density as a default; map-first dispatch (Onfleet, https://onfleet.com/assignment-and-dispatching, dark map with floating cards, seen) is not a given for our office parcels.

Not available: no cash or reconciliation table (the money screen) was found, and no manager "day's problems" summary was found. Visual direction for U-3 cash and U-4 finance is unsupported by any reference. Uber's driver app is dropped from the references because it was never seen. A-52 stays for the ui-designer to test.

Taste link: the client likes "clear, big buttons" and dislikes "busy dashboards with many charts" (D-12). No reference seen has a chart; Track-POD's dense table is the nearest thing to a busy screen and is marked as a refuse.
