# Visual review (hero)
Viewed: 3 hero screens, 30 views (S-06 11, S-20 6, S-30 13), all over http://localhost:8780, styled, client view (#client / #state-*) first. Not viewed: S-20 Arabic, S-20 error/unsent at 768 and 360, S-06 error/hub at 768, S-30 English default at 768 (only Arabic seen), the Review bar when opened, S-06 loading and save-failed states, S-30 loading/error/non-cod states. Screenshots were downscaled and cannot be saved; where a number is given it was measured with a DOM query, not estimated by eye.

## Scores
| Screen group | Hierarchy | Spacing | Type | Colour | Brand | Feel | Craft | Polish | Mean |
|---|---|---|---|---|---|---|---|---|---|
| S-06 clerk register (desktop first) | 7 | 7 | 7 | 8 | 6 | 7 | 7 | 6 | 6.9 |
| S-20 manager cash table (dense) | 8 | 7 | 8 | 8 | 7 | 8 | 8 | 5 | 7.4 |
| S-30 courier outcome (phone) | 8 | 8 | 8 | 8 | 7 | 8 | 8 | 7 | 7.8 |
Overall mean: 7.4/10

## What works
- Colour discipline is real. Burnt orange (rgb 194,65,12) appears once per state as the primary button; green is used for selection, totals and header; status uses tinted chips with icon plus word. S-20 default 1280: one orange "Check and close the day" under a calm table. This is the clearest expression of "calm" and "fast" on screen.
- S-20 at 1280 is the strongest screen: full-width ledger, 82px rows, 48px hand-in fields, "25.00 CUR short" red chip with triangle versus "No difference" green chip, 2px-ruled office total row. No charts or tiles (client disliked busy dashboards).
- S-30 at 360 is the most product-like screen. The whole task fits one 740px view: route line with orange current stop, tinted card with "250.00 CUR" at about 44px, one 75px orange button that states the amount, an outlined "Amount is different" below. Matches "clear, big buttons" and "trustworthy" (amount shown before the final tap).
- Segmented choices with tick plus green fill (S-06 walk-in/hub, zone) read clearly, not colour alone.
- Arabic is a true mirror on S-06 and S-30 (header order, labels right-aligned, route line and arrows flip, IDs and amounts stay left-to-right). Arabic provisional notice exists.
- Error states name the person or field in a tinted alert (S-06 "Missing: Delivery address, Zone", S-20 "Add a reason for the difference for Omar Saleh") rather than a modal.

## Findings
V-01 | MAJOR | S-20 / default | 768 and 360 | At 768 the table is squeezed into 718px: courier names wrap to two lines ("Omar / Saleh"), the hand-in field is 133px and its text touches the edge, the Reason field is 66px wide and shows only "note" (its text is 184px wide). At 360 (stacked cards) the hand-in field is only 80px wide while its text needs 133px, so "400.00" is cut off and only the "CUR" suffix is visible; the Reason field is 65px. The primary typed value of the screen is unreadable. | 06 section 7 rule 5 promises full-width labelled cards with no wrapped numbers; the "fast" and "trustworthy" claims of S-20 fail where the field is the point. | Raise the card breakpoint (about 900px) or drop to fewer columns at tablet; in cards make hand-in and reason full-width fields; keep names on one line.
V-02 | MAJOR | S-06 / default and hub | 1280 (also Arabic) | Content is a 760px column pinned to the left edge (x=0) while the header spans 1280px, leaving about 520px of blank white on the right (mirrored to the left in Arabic). The form is one column of 56px-high fields; the orange Save button sits at y=1167 of a 1304px page, so on a 1280x900 PC the primary action is below the fold on first view. Next to S-20, which fills its width, S-06 looks unfinished. | The clerk is on a shared desktop PC and "fast" is a feel word; first screen shows 6 fields and no action, and an empty half of the page undermines the finished look. | Centre the column or use two columns (sender and recipient left, parcel details and the live price line plus Save right); keep the price line and Save visible without scrolling at 1280x800.
V-03 | MAJOR | S-30 and S-06 / language toggle | 1280 | After switching to Arabic and back to English (reproduced twice on S-30), the page is half Arabic: heading "تأكيد النتيجة" and button "المبلغ مختلف" stay Arabic, while the card and primary button are English; the toggle still says "English" although dir=ltr and lang=en. | A client or tester toggling both ways sees a broken page; undermines "trustworthy" and the RTL claim. | Restore all data-copy elements when returning to English, and make the toggle label follow the real language.
V-04 | MINOR | S-06 / S-20 / header | 360 (S-06 in Arabic too) | Header is 143px high in English and 172px in Arabic (19 to 23 percent of a 740px screen); the wordmark wraps to "Nile / Express", the search placeholder is cut ("Parcel ID or phone nu"), and in Arabic "Sign out" drops under the language button. | Scaffolding-like weight above the task on a small screen. These are desktop-first screens, so minor. | Collapse search to an icon button on narrow widths; keep the wordmark on one line.
V-05 | MINOR | S-20 / unsent | 1280 | Hany Reda row shows a green "No difference" chip next to a yellow "provisional" expected figure and a flag that 60.00 CUR is not applied; the chip is reassuring while the number is not final. The handed-in column also shifts left versus the default state because the row grows. | Trust: a green "all good" beside an unconfirmed figure. | Replace the chip with a neutral "pending" chip until the flagged entry is applied; keep column widths fixed.
V-06 | MINOR | S-06 / offline | 1280 and 768 | The same sentence appears twice: a blue strip at the top ("No connection. What you typed is kept.") and a yellow alert with "Try again". | Noise on a screen meant to be calm. | Keep one message (the alert with the action).
V-07 | MINOR | S-30 / correction vs default | 360 | The correction state is identical to the default except the button label "Save correction"; no marker that an earlier outcome is being changed. | Two states that mean different things look almost the same. | Add a short tinted line above the card ("You are correcting a saved outcome").
V-08 | MINOR | S-20 / default | 1280 | The "Tarek Yousef" row is 66px high; the stated minimum is 72px (other rows 81 to 82px). | Rhythm slightly uneven. | Apply the same min-height to every row.
V-09 | MINOR | S-30 / Arabic | 360 | The Arabic provisional notice (14px) sits at y=740, just below the first screen, so it is invisible without scrolling on a 740px phone. | The protocol wants it visible in the client view. | Place it under the header in Arabic.
V-10 | TASTE | S-30 / default | 360 | Primary button sits in the upper third; the lower 45 percent of the screen is blank. | Driver apps the client likes pin the main action to the thumb zone at the bottom. | Consider a bottom-anchored action area.
V-11 | TASTE | all | 1280 | Brand personality is restrained: the wordmark is small in a dark band and the burnt orange is deliberately dull; S-06 in particular reads as a tidy generic form. | Brand expression scores 6 to 7: consistent and calm but not yet memorable. | Allow a little more green in the page frame (for example the section header band or totals) without adding noise.

## Verdict
fix round needed. Overall mean 7.4 (not below 7, so not redo direction), but three MAJOR findings are open (V-01, V-02, V-03). The visual direction itself (colour rules, orange only for next move, chips with icon and word, 72px phone button, true RTL mirror) is strong enough to roll out. Fix S-20 narrow layouts and S-06 desktop composition before the other 30 screens are built, because they set the table, form and header patterns the rest will copy. No BLOCKER. Orange hue and Arabic wording remain client decisions (Q-75, provisional Arabic).

## Viewed-states log
URL | state | width | observation
http://localhost:8780/mockups/S-06.html#client | default | 1280 | Styled; header band, 760px left-pinned card, 6 fields, 520px blank right; Save below fold (y=1167)
http://localhost:8780/mockups/S-06.html#client | default, scrolled to bottom | 1280 | Price hint (green tag line), orange Save 234x56 plus "Clear form" link; tidy
http://localhost:8780/mockups/S-06.html#state-error | error | 1280 | Red alert naming Delivery address and Zone; red field borders with icon plus text; Walk-in selected with tick
http://localhost:8780/mockups/S-06.html#state-hub | hub mode | 1280 | Title "Hub batch, parcel 19 of 20", Hub selected; no visible progress cue beyond title
http://localhost:8780/mockups/S-06.html#state-offline | offline | 1280 | Duplicate offline message (strip plus alert); Try again outlined, not orange (matches D-91)
http://localhost:8780/mockups/S-06.html#state-offline | offline (carried over after hash change) | 768 | Same duplicate message; fields intact
http://localhost:8780/mockups/S-06.html#client | default (after reload) | 768 | Single column fills width, no overflow, segmented rows even
http://localhost:8780/mockups/S-06.html#client | default | 360 | No horizontal overflow (scrollWidth 360); header 143px, wordmark wraps, search placeholder truncated
http://localhost:8780/mockups/S-06.html#state-error | error | 360 | Alert wraps to 2 lines; title wraps; fine
http://localhost:8780/mockups/S-06.html#state-error | error, Arabic | 1280 | True RTL mirror, content hugs right, blank left; phone example inside bdi dir=ltr (DOM and computed style confirmed; glyph order in the low-res capture could not be confirmed by eye)
http://localhost:8780/mockups/S-06.html#state-error | error, Arabic | 360 | Header 172px, "Sign out" on its own row; form and chips mirror correctly
http://localhost:8780/mockups/S-20.html#client | default | 1280 | Full-width ledger; rows 82/81/66px; inputs 190x48; 1 orange button; strong
http://localhost:8780/mockups/S-20.html#state-error | error | 1280 | Two stacked red alerts, red borders on Hany and Omar reason fields, dashes for unknown expected; clear
http://localhost:8780/mockups/S-20.html#state-unsent | unsent entry | 1280 | Yellow "provisional" chip and flag note, green "No difference" beside it (V-05)
http://localhost:8780/mockups/S-20.html#state-default | default | 768 | Table 718px; names wrap, hand-in 133px, reason 66px (V-01)
http://localhost:8780/mockups/S-20.html#state-default | default, top and scrolled | 360 | Stacked cards, no overflow (scrollWidth 360); hand-in 80px wide showing only "CUR", reason 65px "note"; page 2193px tall (V-01)
http://localhost:8780/mockups/S-30.html#client | default | 360 | Fits 740px; amount about 44px; button 320x75; secondary 320x56; strong
http://localhost:8780/mockups/S-30.html#state-other-error | other, error | 360 | Red note field with icon plus text; orange Save; clear
http://localhost:8780/mockups/S-30.html#state-offline | offline | 360 | Blue info alert above the card; layout otherwise unchanged; calm
http://localhost:8780/mockups/S-30.html#state-absent | recipient absent | 360 | "Nothing collected" in place of amount; orange Save; no amount confusion
http://localhost:8780/mockups/S-30.html#state-correction | correction | 360 | Same as default except "Save correction" (V-07)
http://localhost:8780/mockups/S-30.html#state-correction | correction, Arabic | 360 | Route line flips, orange stop on the left; button and card mirror; good
http://localhost:8780/mockups/S-30.html#state-other-error | other error, Arabic | 360 | Mirrors; error icon on the right side of the message; notice at y=740 below fold (V-09)
http://localhost:8780/mockups/S-30.html#state-other-error | other error, Arabic | 768 | Phone column about 400px centred between pale margins; header band matches column width
http://localhost:8780/mockups/S-30.html#state-default | default, mixed language after toggling back | 1280 | Half Arabic, half English (V-03); reproduced on a second try
http://localhost:8780/mockups/S-30.html#state-default | default, Arabic | 1280 | Centred phone column about 420px; full mirror; good
http://localhost:8780/mockups/S-30.html#state-default | default, toggled back to English | 1280 | Mixed again: Arabic heading and secondary button (V-03)
