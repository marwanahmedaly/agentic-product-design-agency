---
name: writing-ux-copy
description: Copy-deck method for after the screen inventory exists, before or alongside UI mockups - every label, button, error, empty state and onboarding string keyed to a screen element in the client's tone of voice, in the table format the linter and the mockups read.
---

# Writing UX copy

## Rules
1. **Every string has a key** `screen.element` (e.g. `home.title`, `book.error_slot_taken`) and lives only in `05_content.md`. Mockups reference keys and show the deck text exactly as written, so the text you write is the final displayed text.
2. **Tone:** derive 3 tone words from the brief's feel words. Write them at the top with one "we say / we never say" example each.
3. **Buttons are verbs** naming the result ("Book appointment", not "Submit"). Errors say what happened, why if known, and what to do next, in under 20 words, without blame ("That time was just taken. Pick another."). Empty states explain and offer the next action.
4. **Real copy only.** If you lack a fact (a price, a policy), write a `{variable}` in braces and raise a `Q-xx` with the next free number (design-team-protocol, Identifiers): its entry goes once in the deck as a plain line without a leading `|` (`Q-31 | question | proposed default`), and you name it in OPEN. Variable names stay in English in every language.
5. Plain language: short sentences, the user's words from the brief, consistent terms (one name per concept; keep a short glossary).
6. Keep length realistic; note max length for any string that must fit (buttons, tabs).
7. Cover every state in `04_screens.md`, including error and empty.
8. **Languages:** write non-English copy as a translator would for that audience, not word for word. Every row of a language that no native speaker has reviewed is `provisional` in the `review` column (design-team-protocol, Truthfulness); list those under OPEN as needing a named human reviewer. Include keys for form legends such as the required-field note and skip links on every screen, in every language the deck covers. In right-to-left strings, use Latin words or digits only for product names.

## What the linter reads in this file
- Every line that starts with `|` is a string row: first cell = key, second cell = text. Keep the glossary as plain lines without a leading `|`, as in the template, so glossary terms are not read as keys.
- Keys use letters, digits, `.`, `_` and `-` only, are unique across the whole file, and the text cell is never empty.
- The words `lorem ipsum`, `TBD`, `TODO` and `XXX`, in any letter case and anywhere in the file (keys, text, notes, headings), fail the deck as placeholders. For a to-do product write `task`, `list` or `to-do` with the hyphen; a key like `todo.title` or a text like "Todo list" fails.
- Arabic is checked against the mockups only when the third header cell of a table is exactly `ar` (see the bilingual format below).
- The deck is a handoff file (design-team-protocol, Handoff files): notes say what a string is for and its limits, as decided. A finding id (`V-`, `W-`, `C-`, `A11Y-` with a number) or review file name (`07_*.md`, `08_*.md`, `09_*.md`) anywhere in the file is a warning while building and an error in the final check; the history of a change goes in your fix reply. Leave tap budgets out of the deck; they live in `00_strategy.md`.
- A `Q-`, `A-` or `D-` entry line in the deck whose id also has an entry line in another file is a shared-id warning. Write entries only for ids you add; for a question, assumption or decision from `01_`, `03_` or `04_` files, name its id beside the string it shapes.
- Flow tests click controls by your keys, and the linter flags every key a test uses that the deck lacks. When you rename or remove a key, list old and new in SUMMARY so the lead can have the tests updated.

## Format (ALWAYS exactly): `05_content.md`
```
# Copy deck
## Tone: <word>, <word>, <word>
we say: ... / we never say: ...
## Glossary
term | meaning | never call it
## Strings
| key | text | notes |
|---|---|---|
| home.title | Your appointments | max 30 chars |
```
One table row per string, keys unique, key written with backticks optional.

**Bilingual deck (Arabic):** use this header for every string table, `ar` third:
```
| key | text | ar | review | notes |
|---|---|---|---|---|
| common.skip | Skip to main content | انتقل إلى المحتوى الرئيسي | provisional | skip link, first focus stop on every screen |
```

## Done when
Every "Content needs" key listed in `04_screens.md` exists in the deck; none of the placeholder words above appears anywhere in the file; error and empty strings exist for each screen that has those states; every non-English row has a `review` value; no finding id or review file name appears in the file.
