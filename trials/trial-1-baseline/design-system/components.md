# Components (ui-designer, fix round 1)
Rules: colours only from tokens; every class is defined in mockups/assets/mockup.css; no inline styles; no `:has()`; no overflow clipping on focusable rows; focus ring 3px on every interactive element (white ring on dark bars); one primary action per screen; actions are `<a class="btn">` links in the prototype (real build: `<button>`, A11Y-12). Brand orange (accent) is for the logo tile and the current-nav marker only, never a status (C-14).

- State sections: default state is the LAST `<section data-state>`; non-default states are hidden unless targeted (`section:target ~ section[data-state="default"]` hides the default). Works without JavaScript and without `:has()`.
- Reviewer bar `.mock-bar` (lang=en, dark, dashed orange rule): state links and sample sign-ins. Not product UI.
- Office shell: `.app-header` (brand, lookup box `.hdr-search`, signed-in name, sign out) + `.shell` with `.nav-side` (5 role items) + `.main-col`.
- Phone shell: `.appbar` (h1, back link) + `.statusbar` (online, or `.is-offline` inverse bar) + `.page.phone`.
- Buttons: `.btn`, `.btn-primary`, `.btn-quiet`, `.btn-block`, `.btn.is-off` (inactive, `aria-disabled`, reason line via `aria-describedby`), `.link-btn`.
- Forms: `.field` + label (required marker `.req` `*` plus `.sr-only` "required"), `.input`, `.help`, `.err`, `fieldset` + `.choice` / `.opt` (`.is-selected`), `.outcome-grid`, `.sticky-actions` (keeps Save on screen).
- Status: `.chip` neutral (hollow circle), `.chip.prog` in progress (solid circle), `.chip.ok` done (square), `.chip.act` needs action (triangle); always with words. Offline = `.statusbar.is-offline`.
- Alerts: `.alert-error` (needs action, triangle icon), `.alert-ok`, `.alert-info`.
- Lists and tables: `.list` + `.item`, `.pid` (nowrap, left-to-right id), `.name`, `.addr`, `.chips` (chips on their own line); `.table` (real table, `th scope`, cell labels shown only on narrow screens), `.strip` figures, `.big-count`, `.big-price` + `.price-panel`, `.kv`.
- Overlays: `.stage` + `.dim` (inert) + `.scrim` (positioned, z-index 1, so the dimmed page cannot paint over the dialog, W-200) + `.modal` (S-10, S-21). S-21 is `role="alertdialog"`: initial focus on "Stay signed in", focus returns to the previous control, announce at 2:00, 1:00 and 0:30 only, same control keeps focus while "One moment..." shows (A11Y-25, build note).
- Choice links (fix round 2, A11Y-22): `a.opt` carries no radio/checkbox role. The chosen one has `aria-current="true"` plus a filled marker shape (`a.opt::before`, `.is-check` for a square). Real build: native `input type=radio` / `checkbox` inside `label.opt`.
- Tick rows (A11Y-37): the whole row is `<li><label class="item">` with a native checkbox, so the name holds id, recipient and the action word; used on S-06, S-07 (desk), S-08, S-20.
- Page landmark: every state section holds exactly one `<main>` (S-02, S-05 to S-08 carry the chrome inside each state) and one level-1 heading (native `h1` in the default state, `role="heading" aria-level="1"` in the others, because the linter allows one `<h1>` per file).
- Status bar: the dot is followed by a span that takes `flex: 1 1 12rem`, so the dot never sits alone on its own line (W-108).
- RTL: `dir=rtl`, logical properties, `.ltr` islands for ids, phones, amounts; chevrons mirror automatically.
