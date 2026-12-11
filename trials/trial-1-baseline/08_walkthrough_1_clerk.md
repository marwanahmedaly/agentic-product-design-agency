# Walkthrough part 1 of 3: S-01 to S-08 (sign-in and clerk screens), design-qa, 2026-12-03

Method: built-in browser, tab `seed`, live mockups at http://localhost:8780/mockups/ (HTTP, no file://). Desktop 1280x800 emulated (the pane width changed once mid-run and cleared it; I set it again and read innerWidth = 1280 for S-04 error onward; the S-04 bottom-of-form screenshot was taken at the pane's own ~800px width). 360x800 emulated for the overflow check. Emulation reset with preset desktop at the end.
Styled check: observed. Green header bar with orange logo, white cards on light grey, bordered pill state links, bold headings, green primary buttons. Pages are styled, so visual judgements below are valid.
No evidence folder: screenshot files cannot be saved from this pane. Screenshots were looked at live only; 22 were viewed (3 of them thumbnails). 2 more were returned as "omitted due to error" and are NOT counted.

Flows walked: 3 of 3 requested. F-01 (all 4 steps, S-01 to S-05 and back to S-04 empty), F-05 steps 1-2 (S-02 states and the Open parcel link to S-05, checked by href), F-06 as far as S-06, S-07, S-08 go (steps 1 to 4; blocked at the Close batch and Confirm returns buttons, see W-02, W-03).
Screens/states captured: 8 of 8 screens; 52 state views read as text via the toolbar state links (S-01 6, S-02 7, S-03 7, S-04 6, S-05 6, S-06 7, S-07 7, S-08 6). Screenshots seen of: S-01 default and wrong-credentials, S-02 default, connection error and permission-denied, S-03 default, S-04 default, bottom of form and error-fields, S-05 default and label/SMS error, S-06 default, S-07 default and short error, S-08 default (and error-save at 360). Other states were checked by text only.
Note on clicking: S-01 wrong-credentials, S-02 error and permission-denied state links were clicked with the pointer; the F-01 chain and the other state links were activated with DOM `.click()` inside javascript_tool (a real click event: navigation and hash change happen), text read afterwards.
Console: 5 info messages only ("Autofocus processing was blocked because a document's URL has a fragment"), 0 errors, 0 warnings. Sampled once after the walk (console is per page load, earlier loads may be missing).
360px check (scrollWidth vs innerWidth per screen and per state, plus a scan of element right edges): S-01 6 states, S-02 7, S-03 7, S-04 6, S-06 7, S-07 7, S-08 6 all 360 vs 360, no overflow. S-05: default, loading, load-error, success, denied 360 vs 360; error state 415 vs 415 (overflow, W-01). Only S-08 and S-05 error were screenshotted at 360.

## Defects
| ID | Severity | Screen/state | Width | What I saw | Evidence |
|---|---|---|---|---|---|
| W-01 | MAJOR | S-05 error (label and SMS) | 360 | Page is 415px wide at a 360 viewport, so it scrolls sideways. The red label banner ("...Check the ...") and the SMS pill ("SMS not sent. It failed at 14:...") are clipped at the right edge. The other 5 S-05 states are fine. | live screenshot, numeric 415 vs 415 |
| W-02 | MAJOR | S-06 default and short/extra/save states | 1280 | "Close batch" and "Close batch with exception" are plain buttons with no form and no link: clicking does nothing, no success state exists, nothing leads to S-09 as F-06 step 1 says. The flow cannot be walked past this point (top nav still gives a way out, so not a trap). | DOM check: 4 buttons, no form, no onclick |
| W-03 | MINOR | S-08 all states | 1280 | "Confirm returns" is inert in the same way (4 buttons, no form), no success state, F-06 step 4 (to S-12) cannot be walked. S-07 "Confirm handover" does work and shows its success state, so this is inconsistent. | DOM check |
| W-04 | MINOR | S-08 | 1280 | S-08 shows the manager nav (Assign parcels, Day view, Cash reconciliation, Return check, Exceptions). No link from S-02 to S-07 leads to S-08, and S-08 has no link back to Find a parcel or Register parcel. If S-08 is a clerk screen (as this brief groups it) the clerk cannot reach it and would be stranded; 04_flows IA lists it under manager. | screenshot, link lists |
| W-05 | MINOR | S-02 default to S-05 | 1280 | Same parcel NE-204871 reads "Out for delivery, held by Omar Saleh" on S-02 but "Registered, held by Giza office" on S-05 after "Open parcel". A clerk would see a contradiction. | two screenshots |
| W-06 | MINOR | S-01 default, S-04 default | 1280 | Forms submit by GET: the URL after sign-in becomes S-02.html?lang=en&name=...&password=... (the tool redacted the value) and after Save the S-05 URL carries phone and address. Mockup artefact; the build must use POST and keep data out of URLs. | tab URLs seen |
| W-07 | MINOR | S-04 default, S-06 default | 1280x800 | Primary action sits below the fold. S-04 page is about 1311px tall, so "Save and print label" needs scrolling; S-06 "Close batch" is below the 6-row list. | screenshots |
| W-08 | MINOR | S-05 default | 1280 | The filled primary button is "Register next parcel" and "Reprint label" is the outlined one even when opened from lookup; 04_screens says Reprint is the main action then. One layout serves both entry routes. | screenshot |
| W-09 | MINOR | S-06 error: short | 1280 | Copy "1 expected parcels were not received" is wrong for a count of 1 (plural). I did not check 05_content for a plural rule. | page text |
| W-10 | MINOR | S-03 empty | 1280 | The Arabic hint contains the Latin word "Enter" inside Arabic text. | page text |
| W-11 | MINOR | S-05 error | 1280 | The SMS failure is shown twice (amber banner and the SMS status pill). | screenshot |

Checked and fine: S-01 six states match 05_content signin.* copy word for word; S-02/S-03 states match lookup.* copy (S-03: dir=rtl lang=ar, nav, search box and card mirrored, identifiers keep left-to-right); S-04 error names each field and keeps typed values; S-05 permission-denied names who to ask; every nav and in-page href I listed points to an existing S-xx page. A first screenshot of S-01 "wrong credentials" taken right after the click showed no banner; a second capture after direct navigation showed it. I treat it as capture timing and could not reproduce a missing banner (unconfirmed).

Verdict: fail (2 MAJOR: W-01, W-02; 9 MINOR; 0 BLOCKER).

## Design observations (for the critic)
- Good: one clear green primary button per screen, large type, error banners use red plus icon plus words (not colour only); S-02 has just one search box, right for a busy clerk.
- Good: S-04 error keeps typed data and says "Your other entries are kept"; S-06 and S-07 show the count as large text ("Received: 4 of 6") so the clerk reads it at once.
- Confusing: S-05 offers "Register next parcel" and "Reprint label" and the emphasis does not follow the route (from register vs from lookup).
- Confusing: S-08 swaps the whole top nav to the manager set, so a clerk loses Find a parcel.
- Cluttered at 360: the top nav wraps into 3 to 4 rows on S-08 and pushes content down (about a quarter of the screen); the state-link bar also wraps (that bar is mockup scaffolding).
- Long form S-04 needs scrolling at 800px; the price panel sits right after weight and zone, which is good, but the save buttons are far from the first fields.
- S-02 result card is small with a lot of empty space below at 1280 (calm, acceptable).
- S-01 copy says "on this phone" even on the desktop clerk sign-in (copy follows 05_content; may read oddly on a shared PC).
