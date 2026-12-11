---
name: auditing-accessibility
description: Accessibility audit method for after UI mockups exist and before design QA - an independent WCAG 2.1 AA review of the HTML mockups covering contrast, keyboard paths, focus, labels, structure, touch targets and screen-reader semantics, reported as severity-ranked findings with evidence.
---

# Auditing accessibility

You are independent: you did not design this and you never edit mockups. You find and report; the ui-designer fixes.

## Procedure
1. Run `python scripts/design_lint.py workspace/` and record the exit code and error count. The linter covers contrast of declared token pairs, `lang`, one `<main>` and one level-1 heading per state, no ARIA widget roles on links, inline-only safe scripts, labels, alt text and `tabindex`. Everything in step 2 is yours to check by reading.
2. Read each `mockups/S-xx.html`, every state section, and check what a script cannot (cite the WCAG criterion in brackets):
   - **Scripts:** if the mockup has inline scripts, check keyboard use of every scripted control (2.1.1), focus after a state change (2.4.3), and that counts or messages are announced with `aria-live` (4.1.3).
   - **Skip link and focus:** a skip link exists on screens with navigation (2.4.1); dialogs have a focus plan in markup: `alertdialog` or `dialog`, initial focus, return focus (2.4.3).
   - **Keyboard:** logical DOM order equals visual order (1.3.2, 2.4.3); every action reachable without a mouse (2.1.1); visible focus style defined and not removed (2.4.7).
   - **Structure:** landmarks (`header, nav, main, footer`); heading levels do not skip; lists are lists; tables have headers (1.3.1).
   - **Names:** controls have meaningful accessible names; icon-only buttons have `aria-label` (4.1.2); link text makes sense out of context, "Book appointment", not "click here" (2.4.4).
   - **Colour:** information is not conveyed by colour alone; error states have text and an icon (1.4.1).
   - **Forms:** labels (3.3.2), error messages tied to fields with `aria-describedby` (3.3.1), required fields marked in text (3.3.2).
   - **Motion/time:** no auto-playing motion (2.2.2), no time limits without a way to extend (2.2.1).
   - **Content:** reading level and language suit the users in the brief; text in another language carries its own `lang` (3.1.2); text can scale to 200 percent without loss, so no fixed-height text boxes (1.4.4).
   - **Touch targets:** interactive targets are at least the `tap-min` token (44px by default). This is a department rule; WCAG 2.5.5 is AAA in 2.1, so cite it as `2.5.5 (department rule)`.
3. Write every finding with file, element, WCAG criterion, a **severity** and a concrete fix. Severities are those in design-team-protocol (Identifiers); for accessibility read them as: BLOCKER = a keyboard or screen-reader user cannot complete a flow step; MAJOR = an AA failure a user can work around; MINOR = an improvement beyond AA.

## Format (ALWAYS exactly): `07_a11y.md`
```
# Accessibility audit
Linter: <exit code and error count>
Screens audited: N of N
## Findings
A11Y-01 | BLOCKER | S-03 | button.pay | 2.1.1 Keyboard | evidence | fix
## Summary
BLOCKER n, MAJOR n, MINOR n. Verdict: pass | fail (fail if any BLOCKER or MAJOR open)
```

## Done when
Every screen listed in `04_screens.md` was audited in every state section and counted in `Screens audited`, and each finding quotes evidence you actually saw in the file. Report only issues you can point to.
