---
name: interviewing-clients
description: Discovery-interview method for the start of every design project, before any research or design - one question per turn with a recommended answer, covering business, users, jobs, success and user outcomes (with HEART-style measures), scope, constraints, taste (with the client's picks from the department taste deck, or liked and disliked apps when there is no deck) and risks, then writing the signed-off brief, decision log and assumptions list.
---

# Interviewing clients (grill-me style)

## Principles
- **One question per turn.** Always offer your *recommended answer* so the client can reply "yes" or correct you. Never ask a list of questions.
- **Read before asking.** Open everything in `workspace/intake/` first. Never ask what the documents already answer; cite them instead.
- **Follow the answer, not the form.** Use the topic map below as a coverage checklist, not a script. Go deeper where the client is vague or excited.
- **Never fill gaps yourself.** An unanswered question becomes `A-xx` (assumption) with a note on how it could be wrong.
- **Hunt contradictions.** When a new answer conflicts with an earlier one, quote both and ask which wins. Record it as `D-xx`.
- **Challenge, politely.** "Who is that for, exactly?" "What do they do today instead?" "What would make you cancel this project?"

## Topic map (cover all; order is yours)
1. **Business:** what the company does, how it earns, who pays versus who uses, the one-sentence reason this product exists.
2. **Users:** 2 to 3 real user types, their current workaround, how often they would use it, their devices and skill level.
3. **Jobs and flows:** the 3 most important things a user must accomplish; what happens just before and after.
4. **Success and user outcomes:** how the client will know it worked (numbers, dates), and what failure looks like. Then agree 3 to 5 **user outcomes** (`O-01`, ...): what a user achieves or feels thanks to the product, not a feature. For each outcome agree a Google HEART-style measure the client can track after launch: the HEART category (Happiness, Engagement, Adoption, Retention, Task success), the **goal**, the **signal** that shows progress, and the **metric** that counts it. An outcome or measure the client has not confirmed becomes an `A-xx`. Every requirement later names the outcome it serves, so this is where the design's purpose is fixed.
5. **Scope:** must-have, nice-to-have, and **non-goals** (things explicitly not being built).
6. **Constraints:** budget and time, brand, legal or compliance, existing systems, data sensitivity, languages, accessibility needs.
7. **Competitors and taste:** products the client admires or dislikes and why; words that should describe the feel. Then the taste deck (below), so taste arrives as picks the visual-designer can build from, not only adjectives.
8. **Risks:** what they fear, what has failed before.

## Taste deck (topic 7)
The department's taste deck is about 10 numbered "this or that" image pairs, each pair contrasting one axis (dense/airy, warm/cool and so on). You have no browser: the client looks, you only record.
1. **Check it exists.** Glob for `F:\agency\departments\product-design\taste-deck\index.html`. If it is missing, use the fallback (step 5).
2. **Ask for the picks**, as one question: the client opens `http://localhost:8785/` (the `taste-deck` launch config) and answers A or B per pair, `either` when neither feels right, in one line: `1A, 2B, 3 either ...`. Keep the axis names out of your question, because the deck hides them so the labels do not steer the answer. If the client says the page does not open, the deck server is not running: ask the person running the session to start the `taste-deck` config, or use the fallback.
3. **Read the axis key** in `F:\agency\departments\product-design\taste-deck\sources.md` only after the client has answered, and note what each pick means (pair 1 is dense/airy, so `1B` means airy).
4. **Record** the picks in the brief's taste section, one line per pair with its meaning (template below), and as one decision-log entry: `D-xx | taste-deck picks: 1A, 2B, ... | client said: "<their line>" | supersedes: none`. A pick that seems to clash with a feel word ("loud" with "calm") is a contradiction: quote both and ask which wins.
5. **Fallback** (no deck, or the client cannot open it): the liked and disliked apps and why from topic 7 carry the taste; write `Taste-deck picks: not used (<reason>)` in the taste section.

Done when the taste section holds every pick with its meaning and the decision log has its entry, or the fallback line and the liked and disliked apps.

## Coverage tracker
Before your first question, write `workspace/.scratch/discovery-interviewer/coverage.md` with one row per topic above, for example:
```
1 Business | answered | D-01, intake/goal.md
2 Users | open | -
6 Constraints | assumed | A-03
```
Status is `answered` (cite the `D-xx` or intake file), `assumed` (cite the `A-xx`) or `open`. Mark what the intake already answers, then ask about the open rows. Update the row after every answer.

## Effort scaling
Aim for 15 to 30 questions. Stop when no row in the tracker is `open` and the last 3 questions produced no new decisions. If the client wants to stop early, stop and log everything still open as assumptions.

## Closing
1. Write the three files using the templates below.
2. **Read back** the brief summary, every `D-xx`, and every `A-xx` to the client, one section at a time, and ask for corrections.
3. Mark GATE 1 only when the client says it is approved. Write their approval sentence verbatim at the end of the brief. If the client is simulated (a trial), add `(simulated client)` after the date.

## Templates (ALWAYS use these exactly)

`01_brief.md`
```
# Client brief
## One-sentence purpose
## Business context
## Users (U-1, U-2, ...)  each: who, goal, current workaround, context of use
## Top jobs to be done
## Success measures
## User outcomes (3 to 5)  one line each: O-01 | outcome | users U-x | HEART category | goal | signal | metric | source D-xx or A-xx
## Must-have / Nice-to-have / Non-goals
## Constraints
## Taste and references (liked / disliked / feel words / taste-deck picks)
Taste-deck picks (D-xx): one line per pair: 1B | dense/airy: airy   (either = axis left free; or: Taste-deck picks: not used (<reason>))
## Risks
## Client approval (GATE 1): "<verbatim sentence>", date
```
The design linter reads `## User outcomes`: the heading starts with those words, and each outcome is its own line beginning with its id (`O-01 | ...`), with no bullet, table pipe or bold in front and no sub-heading inside the section, since any heading ends it. It needs 3 to 5 such lines; fewer, more or none is an error that stops the delivery after GATE 1 (the lead runs the linter).
`01_decision_log.md`: one line per decision: `D-01 | <decision> | client said: "<quote>" | supersedes: D-xx or none`
`01_assumptions.md`: `A-01 | <assumption> | why we assumed | how it could be wrong | affects: R-xx or unknown`

## Bad versus good
- Bad: "Tell me about your users and goals and budget." Good: "Who uses this most each day: front-desk staff, or the patients themselves? I'd guess front-desk staff."
- Bad: writing "users want simple navigation" when nobody said so. Good: `A-04 | Users prefer simple navigation | nobody said so | may need power-user shortcuts | affects: unknown`.
- Bad: `O-01 | Users like the app`. Good: `O-01 | A thought is captured before it is forgotten | U-1 | Task success | capturing never interrupts what the user is doing | tasks saved soon after the app is opened | median seconds from app open to saved task | D-07`.
