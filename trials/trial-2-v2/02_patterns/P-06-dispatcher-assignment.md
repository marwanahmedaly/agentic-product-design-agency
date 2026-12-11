# P-06 Dispatcher assigns work to drivers, with reassign
Problem it solves: Manager assigns parcels to couriers each morning and knows who has what (D-03 job 2, T4).
Examples (opened = loaded in the browser and read this round, 2026-12-04):
- https://onfleet.com/assignment-and-dispatching  (Onfleet; opened directly. Observed in text: manual override to reassign deliveries; automatic flagging of delays and failed deliveries for dispatchers; a single "command center" view of driver locations, route progress and statuses. Observed in the hero image: a dark map with pins and floating "Assign To Driver" cards. Evidence: observed, marketing page.)
- https://www.track-pod.com/features/exceptions-returns-management/  (Track-POD; opened directly. Observed: orders can be moved between active routes; drivers can transfer an order to another driver; linked orders can be assigned to different routes, dates, vehicles and drivers. Evidence: observed, marketing text.)
- https://www.track-pod.com/courier-software/  (Track-POD; opened directly. Observed in the hero image: a laptop screen with a long, many-column order table and a detail panel on the right, next to a phone with the courier's list. The headline says dispatch is by "a single drag-and-drop management dashboard". Evidence: observed, low-resolution marketing image; I could not count rows or read cells.)
Removed: the Bosta job-post URL (now 404) and the Onfleet /dispatch page (404, first round).
Why it seems to work: Assignment is tied to the courier's own list, so "who has what" and "what do I have" are the same data (inferred from the phone-next-to-table image).
Where it fails or costs: No assign screen was seen at readable resolution. No evidence on drag versus checkbox, bulk selection, or handling 350 parcels in the busiest office. Onfleet's dispatch image is map-first; our office parcels are addresses in a zone and the manager asked for no busy dashboards (D-12), so a map is not a given. This is still a weak card.
Visual note: Onfleet is dark, map-first, with floating cards (observed); Track-POD is white, a dense table with small type and coloured status pills (observed, see 02_sources.md reference 5).
Screenshot: Onfleet dispatch hero; Track-POD courier-software hero.
Fit with our brief (cite U-3, D-03, T4): needs bulk-select then one courier choice within 6 interactions; no precedent seen for that count.
Verdict: adapt   Reason: use the shared-list principle and a reassign action; the assign screen is for the UX designer to design and test, not copy.
Confidence: low (marketing pages and images only)
