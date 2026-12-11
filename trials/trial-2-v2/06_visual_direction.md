# 06_visual_direction.md - Nile Express ERP (TRIAL 2, SIMULATED client)
Owner: ui-designer. Date: 2026-12-04. Phase: visual direction and 3 hero screens (S-06, S-20, S-30). Nothing here was seen in a browser by me; every statement about how it looks is a description of what the CSS and markup are built to do (`not browser-checked`).
Labels: `client said` (01_brief.md), `observed` (02_sources.md, by the researcher), `inferred`, `assumed`. New ids in my range: D-90..D-93, Q-75..Q-78, A-85..A-87.

## 1. Mood board (5 references from 02_sources.md; none is a signed-in app, none uses green and orange)
| # | Reference (observed by the researcher) | Borrow | Refuse |
|---|---|---|---|
| 1 | Aramex tracking, EN and AR (liked by the client) | One field, one filled button, colour kept for the action; white ground; a true RTL mirror | Hero photo above the field; the 39px button (our primary is 56px, courier 72px) |
| 2 | DHL tracking | Plain heading, help kept below the task so the first view is one task | The yellow band as a work-screen header (it would compete with status colours); 14px body |
| 3 | Track-POD exceptions page | Status as a pill with a word and an icon; an orange primary beside separate pale status colours; a manager table next to a courier list | 16px rows (too dense for old shared PCs); red Cancel beside green Save (would clash with brand green) |
| 4 | Bosta Arabic dashboard page | Option cards with a clear selected outline (becomes our segmented choices); same brand in AR and EN | Hexagon crops; English-only work screens on an Arabic page |
| 5 | Onfleet dispatch page | Pairing of a calm list with a detail view | Dark map-first layout (no map in this slice) |

Not a reference: Uber's driver app. The client likes it (`client said`, D-12) but the researcher never saw it, so nothing is copied from it. Only the client's words "clear, big buttons" are used: 72px primary and 56px secondary on the courier phone, one primary per screen.
Honest limit: all five are marketing or lookup pages (`observed` by the researcher). The cash screen has no reference at all (02_sources.md, "Not available"); its look is `inferred` from the ledger idea and from P-05.

## 2. Colour roles (tokens in design-system/tokens.json; all hex are my proposal, the client gave only "deep green and orange", Q-75)
| Role | Token | Use | Never |
|---|---|---|---|
| Brand green, deep | `brand-dark` #0B3D2E | the header band, big figures, table top rule | body text |
| Brand green | `brand` #0F5C43 | selected choices, links, totals, success, the wordmark tile | action buttons |
| Brand orange, action | `action` #C2410C (hover `action-hover` #9A3412) | exactly one primary button per screen state | status, decoration |
| Brand orange, vivid | `accent` #F26A1B | non-text only: the wordmark dot, the current stop on the courier route line | text, button fills with white text |
| Status | `danger` #B42318, `warning` #7A4B00, `info` #1D4F91, success = `brand` on `surface-green` | chips, alerts, inline messages, always with an icon and a word | colour alone (R-076) |
| Neutrals | `text` #14231D, `text-muted` #4A5B53, `surface` #F4F7F5, `surface-green` #E3F0EA, `border-strong` #7A8C83 | text, panels, field borders | |

### D-90 Decision on A-52 (orange as primary action colour): adopted, with a darker orange. Tested, not assumed.
- Test: the pair white text on orange. The vivid orange #F26A1B gives about 3.1:1 by hand calculation (below 4.5, so it fails for button text). The darker #C2410C gives about 5.2:1 by hand calculation. Both figures are my arithmetic, labelled `hand-calculated`; the authority is the linter, which reports no contrast error for the 31 pairs in tokens.json (on-action on action, on-action on action-hover, action on bg as a UI component, accent on bg and on brand-dark as UI components, and the others).
- Consequence: the action orange is a burnt orange. The vivid orange stays as an identity colour that never carries text. If the client insists on the vivid orange, white text cannot be used on it; ask (Q-75).
- Whether orange as the action colour is liked is a taste question the client decides (TASTE). Nothing validates it with users (P-08: Track-POD shows the pairing only as a marketing image).
### D-91 Orange means "your next move"
Orange appears only where the user's next step is: the primary button, the current stop on the courier route line, and the dot of the wordmark. Everything that is structure or state is green, neutral or a status colour. Retry in the offline state and the Search button in the header are therefore outlined, never orange. This is the single rule that keeps the screens calm and makes "fast" readable: the eye finds the orange.

## 3. Type pairing (system fonts only, no external fonts; A-86)
- Text: system UI sans (`system-ui, Segoe UI, Roboto, Noto Sans Arabic, Tahoma`). It covers Latin and Arabic with one family on old office PCs and cheap Android phones. Whether Noto Sans Arabic or Tahoma is the Arabic face on a given PC cannot be known without a device test (Q-76).
- Data: system monospace for parcel IDs (`NE-070418`), so an ID is recognisable at a glance and never reads as a word. Amounts and times use the same sans with tabular figures, so columns of money line up.
- Scale (px): 14 small, 15 label, 17 body, 19 lead, 22 section, 30 page title, 44 figure. Weights 400, 600, 700, 800. Page titles 800 with slightly tight tracking; no tracking change in Arabic. Arabic line height 1.75 against 1.5.
- Numerals: Western digits in both languages (Q-29 default); amount, currency, time, IDs are isolated left-to-right runs (`<bdi dir="ltr">`) so mixed text keeps order (R-071, P-07).

## 4. Shape language
- Soft but not toy: controls 10px radius, cards 16px, chips pills. 1.5px strong borders on fields (so a field is visibly a field), 1px quiet borders on cards. No shadows except a 1px lift on the primary hover; nothing floats over content.
- One icon style: 24px grid, 2px stroke, round caps and joins, drawn by hand as inline symbols (check, alert triangle, info circle, wifi-off, arrow, tag, search, clock). Direction icons mirror in RTL.
- Choices are segmented buttons (a real radio input behind a label): a tick plus a green fill when chosen, so it is not colour alone.
- Layout logic uses logical properties, so Arabic mirrors without a second stylesheet.

## 5. Wordmark and mark (drawn inline, also assets/wordmark.svg)
Idea: a river line (the Nile) crossing a green tile, with an orange dot as the next stop. The word "Nile" is heavy, "Express" is medium and quieter. The orange dot is the same orange that later means "your next move".
<svg viewBox="0 0 230 48" width="230" height="48" role="img" aria-label="Nile Express wordmark" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="4" width="40" height="40" rx="10" fill="#0F5C43"/><path d="M11 28c4.2-7 8.4-7 12.6 0s8.4 7 12.6 0" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="33.5" cy="16" r="3.6" fill="#F26A1B"/><text x="56" y="31" font-family="system-ui, Segoe UI, Roboto, Arial, sans-serif" font-size="22" fill="#0B3D2E"><tspan font-weight="800">Nile</tspan><tspan font-weight="500" dx="6">Express</tspan></text></svg>

## 6. Imagery and motion
- Imagery: none. No photographs, no illustrations on work screens (a photo above a field was refused in Aramex). The mark and the icons are the whole image vocabulary. An empty state is a sentence and an action, not a picture.
- Motion: 120 ms colour and 1px lift only; a saving spinner; a gentle pulse on loading placeholders. No counters, no sliding panels, nothing that moves by itself. Everything is switched off under `prefers-reduced-motion`.

## 7. Density rules for tables (S-20 first)
1. One line per courier; every body row is exactly 82px high on desktop (a row without a field is the same height, V-08); the table uses fixed column layout so widths never shift between states (V-05); names never wrap (`white-space: nowrap`, V-01); money 19px with tabular figures; the office total row 22px and heavier, separated by a 2px green rule.
2. The first column is the person; the typed field comes second (hand-in first, Q-42); expected and difference appear after a figure is typed (a blank row shows a dash, not a guess).
3. Difference is always a chip with an icon and the words "short" or "over" (never a minus sign alone); no difference is a quiet green chip and the row is not highlighted.
4. No control in a row is under 44 by 44; the hand-in field is 48px high and 190px wide with the currency inside the field.
5. CHANGED (V-01): the table turns into cards at 1080px and below, not 760px. Between 561 and 1080px a card is a two-column grid: name across the top, then hand-in across the card, then Expected beside Difference, then Reason across the card. At 560px and below it is one column. In every card layout the hand-in and Reason fields are full width with the label above, so a typed value is never clipped; Expected and Difference stay as label-left, value-right rows at 560px and below. Rule for all tables: a typed field is never narrower than its text. (W-01: the table column widths `.ledger .col-*` out-ranked the card width; the card block now cancels them with a rule of equal specificity, and the name, hand-in and Reason cells span the whole card.) A total built on a provisional Expected carries the provisional chip on Expected and on a shown Difference (W-04). A short value such as a count never wraps away from the word before it (W-06). No sideways scroll, no wrapped number tiles; numbers sit in a non-breaking run with their currency.
6. No chart, no tile, no colour bands (D-12).
7. A Difference chip is only green when the Expected figure behind it is final. While Expected is provisional the Difference cell shows a neutral dash (V-05).

## 7b. Form pages (S-06 first)
1. CHANGED (V-02): from 1000px a register form is two zones inside one card, 1080px wide at most, starting at the same left edge as the header content. Zone A: origin, sender, recipient, phone, address, zone (who and where). Zone B: weight, cash on delivery and amount, the price line, Save. Built with two CSS columns and a forced break after the sixth child, so no markup wrapper is needed. D-94 (W-02): the heading and the required legend share one line, vertical gaps are 16px, and an alert's action sits beside its text, so Save stays on an 800px screen with a banner (estimated from CSS, not measured). Every state, including loading, uses the same child order. A-55: the first control has focus on arrival (on S-06 the first origin choice, which is not selected by focus).
2. The price line and the primary action sit at the bottom of zone B so they are visible on a 1280x800 first screen (estimated from the CSS sizes, not yet measured in a browser).
3. From 561 to 999px the form is one column and the action bar is sticky at the bottom of the form (in flow, its own space, 12px padding and a top rule), so Save stays reachable without covering a field; `scroll-padding-bottom` keeps a focused field clear of it. At 560px and below it is plain one column.
4. Narrow pages (`page-narrow`) no longer pin a 760px column to the screen edge: the page keeps the header's left edge and only its children are capped.
5. Offline: if a screen has its own offline alert with the Try again action, do not also show the top strip with the same sentence (V-06).

## 8. Where each feel word shows (pointable)
- Calm: white ground and generous 24px rhythm; one orange object per screen state; status shown in words with soft tinted chips, not red blocks; "Not saved. Nothing was lost." copy sits in a tinted alert, not a modal; motion limited to 120 ms.
- Fast: S-06 is one column in the order the clerk types, with segmented taps for origin, zone and cash on delivery instead of menus; the price line fills as soon as zone and weight exist; hub mode keeps the origin and moves on with "Save and register next". S-30 is one 72px button that already states the amount; S-20 types hand-in first and updates expected, difference and totals as you type.
- Trustworthy: the amount the courier will record is the largest thing on S-30 before the last tap; differences on S-20 are always worded and iconed and never hidden; the total row is ruled off like a ledger; errors name the person or field; hidden prefixes ("Error", "Note") and icons mean no state relies on colour; Arabic is labelled provisional.

## 9. Client view and scaffolding (D-93)
The reviewer bar is a closed `Review` disclosure at the end of the page in normal flow (never floating, so it cannot cover a field at 360px). Opening a page with `#client` hides it. If Arabic is on, a one-line notice that the Arabic text is provisional stays visible even in the client view (R-073, protocol). States are reachable by plain `#state-...` links without JavaScript.

CHANGED (V-09): the Arabic notice is moved by the script to sit directly under the header (under the manager navigation on S-20), as a tinted one-line band, so it is inside the first screen on a 740px phone.

CHANGED (V-03) language switch rule: each copy element keeps its original English text and markup in memory and its plain text in a `data-en` attribute; switching back to English restores both, so the page is never half Arabic. The switch label comes from the same copy key (`lang.toggle`), so it follows the real language. Nothing is stored in the browser.

CHANGED (V-04) narrow office header (760px and below): row one is the wordmark on one line and the search as an icon button (the first press opens the field, the field is then full width); row two is the language switch and Sign out. Estimated height about 108px, down from 143px (estimate from CSS, not measured).

CHANGED (V-07) mode note: a short tinted pill under the title says when a screen is in a special mode. On S-30 correction it currently reuses the existing key `parcel.history.correction` ("Correction") until the content designer supplies a fuller line.

## 10. Open items (my ranges)
- Q-75 Exact brand hex values and whether the client accepts a burnt action orange (#C2410C) with vivid orange used only for non-text. Owner: client via lead.
- Q-76 Which Arabic face renders on the office PCs and phones (no custom font is allowed). Owner: engineering; needs a device test.
- Q-77 Price: the live price line uses a placeholder formula (zone base 20, 28, 36 plus 12.50 per kg) only to show the line updating. Not a rule; D-13 and Q-10 are open. Owner: client.
- Q-78 04_screens.md has no sample for cash in a conflicting entry (NE-070426 is not cash on delivery). Variant U of S-20 shows an illustrative 60.00 CUR flagged line. Owner: ux-designer to supply real sample data.
- A-85 The three extra sample parcel IDs on S-30 (NE-070413 not COD, NE-070414 Other, NE-070415 absent COD) are mine, not in the shared data set. Owner: ux-designer to confirm or replace.
- A-86 Office PCs and phones have system UI and monospace fonts available (inferred from "modern browser, nothing to install", D-11).
- V-10 (TASTE, not changed) S-30 bottom-anchored action area. V-11 (TASTE, not changed) a little more green in the page frame. Both await the lead and client.
- A-87 The prototype's runtime placeholder filling (values such as amounts and names are put into the deck's `{variable}` templates by a small inline script) is how copy stays equal to the deck; without JavaScript the braces show. Owner: lead to confirm this is acceptable (D-92).
- D-92 Copy by key with runtime variables: the element text in the file is the deck text with its `{variables}`; a small inline script fills them and swaps to the Arabic from `data-ar`.
- D-96 (fix round 1) Sample values typed or chosen in the mockups travel to the next page as hash parameters (`#state-x&key=value`). Nothing is stored or sent; this is a prototype device for continuity, not a product design.
- A-88 The S-09 `summary` state and the parcel decision saving and failed states are sample variants added so that list rows lead to the parcel they name. Owner: ux-designer to confirm.
- A-89 Lint and file reading are the only checks run on this round's changes; no script was executed in a browser.
