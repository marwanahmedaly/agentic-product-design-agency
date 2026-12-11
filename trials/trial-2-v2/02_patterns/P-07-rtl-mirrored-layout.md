# P-07 Real RTL: mirrored layout, isolated IDs
Problem it solves: Arabic and English both work, including right-to-left (D-09, 00_strategy.md principle 3: "every screen in scope has an Arabic/RTL treatment or the gap is listed").
Examples (opened = loaded in the browser and looked at; first round unless noted):
- https://www.aramex.com/ae/ar/track/shipments  (Aramex Arabic; opened directly. Observed: the page mirrors, heading and body right-aligned, button left of the field, lang="ar", font starting "Droid Arabic Kufi". The html dir attribute was empty, so the mirroring is done by other means. Evidence: observed, screenshot and DOM check.)
- https://bosta.co/ar-eg/home  (Bosta Arabic; opened directly. Observed: logo and menu mirrored, large right-aligned Arabic headline, hero image on the left. Evidence: observed, screenshot.)
- https://bosta.co/ar-eg/dashboard  (Bosta Arabic dashboard page; opened directly this round. Observed: the page text and the layout are Arabic and mirrored, but the dashboard mockup images inside it are English and left-to-right. Evidence: observed. It shows that even a regional courier does not show its work screens in Arabic in marketing.)
- https://docs.bosta.co/docs/how-to/print-awbs  (Bosta docs; opened directly. Observed: the waybill can be requested in "ar" or "en". Evidence: observed; label layout not seen.)
- https://www.w3.org/International/questions/qa-html-dir  (W3C; fetch summary in the first round, not re-opened. Claimed: put dir and lang in markup, use start/end logical properties, dir="auto" on inputs, bdi around inserted fragments such as IDs. Evidence: reported. The dir and bdi practice comes only from W3C; no product example I opened shows it.)
Why it seems to work: A mirrored layout reads naturally from the right; the same brand colour in both languages keeps the product recognisable (inferred).
Where it fails or costs: Parcel IDs, phones and amounts are mixed-direction content; I did not see how Aramex or Bosta treat numbers in results. The first-round claim that Bosta's Shopify listing lists English only is unverified (not re-opened) and is not relied on. Arabic copy needs native review (provisional until reviewed).
Visual note: Aramex and Bosta switch to Arabic Kufi-style or similar type and mirror the layout; red accent and white ground stay the same (observed). Line spacing "looser" is an impression, not measured.
Screenshot: Aramex AR tracking page and Bosta AR home at 2026-12-04, scaled 0.5; Bosta AR dashboard page, mockups in English.
Fit with our brief (cite D-09, A-07, A-53): every in-scope screen needs an RTL treatment or a listed gap.
Verdict: adopt   Reason: full mirroring (observed in two products). Adopt markup-level dir, bdi and dir="auto" for IDs, phones and amounts on the W3C's authority only, and test with real parcel IDs.
Confidence: high for mirroring practice of public pages, low for number handling (not seen) and for work screens (none seen in Arabic).
