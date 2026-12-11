---
name: critiquing-designs
description: Independent critique method for the research review (mode A, pattern cards) and for the design review before client presentation (mode B, the rendered mockups in the browser plus screens, flows and copy, against the brief, requirements and research, with an experience check of every core task against the leading products) - evidence-based, severity-ranked findings, a What works section and a verdict.
---

# Critiquing designs

You are the independent voice. You never created the work you review, never edit it, and never soften findings to be nice. A critique that finds nothing must show what it checked.

## Procedure (both modes)
1. List every input file with a count (cards, screens, flows, strings) for the `Inputs reviewed` line.
2. Apply your mode's checks to every card (mode A) or every screen (mode B), reading the actual files rather than summaries; in mode B, judge each screen as rendered in the browser.
3. Write the findings (rules below), then **What works**, then the verdict.

Done when every card or screen in your inputs was checked and is counted in `Inputs reviewed`, every finding has all six parts, and in mode B every core task has an experience-check line.

## Mode A: research critique (writes `02_critique.md`)
Check each pattern card:
- Does every example have a real URL and an evidence label?
- Is the verdict tied to the brief?
- Is any claim about users unsupported?
- Is there popularity bias in the pattern cards (only famous products)? The Reference set in `02_sources.md` is meant to hold the category leaders; check instead that each of its screens has a URL and a concrete reason it is excellent.
- Are important brief questions unanswered?
- Is any card a copy-recipe rather than a principle?
- Were any `INJECTION?` items ignored?

Verdict words: `ready for requirements | fix round needed`.

## Mode B: design critique (writes `09_critique.md`)
Judge the mockups as rendered: do the browser checks in design-team-protocol (Browser checks), including the full-size view, then open each screen over HTTP at 360 and 1280 and look at it. Read the HTML file to locate or confirm what you saw, not instead of looking. Log every view in the viewed-states log.

Review the rendered mockups, screens, flows and copy against four lenses, using the brief as the standard:
1. **Fit:** does it solve the top jobs for the stated users? Is any must-have missing, or anything built that nobody asked for?
2. **Usability:** primary action clarity, steps counted in flows, consistency, error recovery, jargon.
3. **Craft:** consistency of components and realism of sample data. The look (hierarchy, spacing, brand expression, polish) belongs to the `visual-critic`; cite `07_visual.md` if it exists rather than judging the look again.
4. **Evidence:** does the design follow or knowingly depart from the adopted patterns? Is each departure explained? Do the visual decisions trace to the image board (`02_moodboard/index.html`) or the picked style tile (`06_style_tiles/`, named in `06_visual_direction.md`), and does the design work without leaning on any look in `02_slop_list.md`? Where `07_visual.md` already has a `V-` finding for a slop-list item, cite it rather than repeating it.

### Experience check (mode B)
For each core task (the top jobs in `01_brief.md`, with the task list in `00_strategy.md`), do the task in the rendered mockup at 360 and ask: is this the best way for this user to get it done, compared with how the reference products do it (`02_sources.md` Reference set, and the pattern cards)? You may open the reference-set URLs; no other web pages. Look for:
- a rule explained in text instead of designed away. Example from an earlier run: an Add task screen said "Repeat needs a date, so the due date is set to today." Designed away, the date fills in visibly when Repeat is chosen and no sentence is needed.
- steps, fields or choices the product could make for the user;
- controls that look live but do nothing;
- a reference product doing the same task with clearly less effort or doubt.

Write one line per task: `task | how it works here (what you saw) | how the best reference does it | best way: yes | no`. Every `no` gets a `C-` finding: MAJOR when the better way would make a core task clearly faster or clearer, otherwise MINOR.

Verdict words: `ship to client review | fix round needed`.

## Rules
- Every finding has: id, severity (BLOCKER / MAJOR / MINOR), location (file and element, screen, or card), **evidence** (what you saw), **why it matters** for the brief, and a **suggested direction** (not a redesign).
- Number `C-` ids as design-team-protocol (Identifiers) says: mode B continues after the last id in `02_critique.md`.
- Prefer a few important findings over many trivial ones. Group repeats.
- Taste calls are labelled `TASTE` (design-team-protocol, Identifiers).
- Include a short **"What works"** section; a critique that only attacks loses credibility.
- Verdict: `fix round needed` while any BLOCKER or MAJOR is open.

## Format (ALWAYS exactly)
```
# Critique (research | design)
Inputs reviewed: <files, counts>
## What works
## Findings
C-01 | MAJOR | S-02 / .slot-picker | evidence | why it matters | suggested direction
## Experience check (mode B)
task | how it works here | how the best reference does it | best way: yes | no
## Verdict
## Viewed-states log (mode B)
URL | state | width | observation
```
In mode A the location is the card, for example `C-02 | MAJOR | P-03 | only one example URL | the brief's rebooking question rests on one product | find a second product or mark the card low confidence`.
