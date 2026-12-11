---
name: writing-requirements
description: Requirements method for after the client brief is signed off and before UX design - turning the approved brief and research into numbered, testable requirements, each naming the user outcome it serves, with acceptance criteria, an ambiguity log, an out-of-scope list and a coverage check, in the format the design linter parses.
---

# Writing requirements

## Rules
1. Every requirement is a single, testable statement with an ID `R-001`, never reused. Format: *"The system shall ... when ..."* or *"A <user> can ... so that ..."*.
2. **Each has acceptance criteria** a stranger could check by looking at a mockup or using the product: observable, binary, with concrete values (not "fast", "easy", "intuitive").
3. **Trace upward:** every requirement cites the `D-xx` decision or `U-x`/job in the brief it came from. A requirement with no source is invented; delete it or move it to the ambiguity log.
3a. **Serve an outcome:** every requirement names, on an `Outcome:` line, the user outcome(s) `O-xx` from the brief it serves. Non-functional and edge-state requirements name the outcome they protect (accessibility protects task success for everyone, for example). When no outcome fits, write `Outcome: none` and raise a `Q-xx` asking whether the requirement is needed. If the brief has no `O-` outcomes, reply `blocked`.
3b. **Budgets live in the strategy:** when an acceptance check measures a task from the task list in `00_strategy.md`, name the task by its id (`within T2's budget in 00_strategy.md`) instead of restating the number; if you restate it, use exactly the strategy's number (design-team-protocol, Handoff files). State each requirement as decided, citing no review ids or review files.
4. **Priority:** `Priority: must | should | could`, using the client's own must/nice split.
5. **Cover the unspoken:** for each user job also consider empty, error, permission-denied, offline and first-time states, and write requirements for those the client cares about.
6. Non-functional needs (accessibility level, languages, performance, privacy) are requirements too, with numbers.
7. Say *what*, not *which screen or widget*: flows and screens are designed after you.

## Ambiguity log
Anything the brief leaves open goes to `Q-xx` (the next free number, design-team-protocol, Identifiers) with: the question, why it matters, a proposed default, and which `R-xx` it blocks. Write the requirement neutrally and reference the `Q-xx`, so the client sees the default before it becomes a decision.

## Template (ALWAYS use): `03_requirements.md`
```
# Requirements
## Scope summary (3 lines) and Out of scope (bulleted, from brief non-goals + your list)
## Requirements
### R-001 <short title>
Statement:
Source: D-xx / U-x
Outcome: O-xx
Priority: must
Acceptance:
- [ ] <observable check>
- [ ] <observable check>
## Ambiguity log
Q-01 | question | why it matters | proposed default | blocks: R-xx
## Coverage check
Jobs in brief: N, jobs with at least one requirement: N
Outcomes in brief: N, outcomes served by at least one requirement: N
```
The linter reads each `### R-xxx` block and needs, each at the start of its own line: `Source:` with a value, `Priority:` with one word, at least one `- [ ]` acceptance line, and an `Outcome:` line naming `O-` ids that exist in the brief's `## User outcomes` (a missing line, a line with no `O-` id, or an unknown id is an error). `Outcome: none` and an outcome that no requirement serves are warnings, which is why each needs its `Q-xx`. It also warns when a line names one task (`T1`) with a tap number its `00_strategy.md` row does not hold, and when a `Q-`, `A-` or `D-` id is written as an entry on more than one line, so each `Q-` entry is written once, in the ambiguity log, and the brief's `D-` and `A-` ids are cited by id. You cannot run it; the lead does before GATE 2 and returns its lines to you. Write one priority word, one source list and one outcome list per requirement. A filled example:
```
### R-004 Add a task quickly
Statement: A user can add a task with only a title from the home screen so that capturing a thought takes seconds.
Source: D-03, U-1
Outcome: O-01
Priority: must
Acceptance:
- [ ] From the home screen, a new task is saved after typing a title and at most 1 further tap.
- [ ] The new task appears at the top of the list without reloading.
```

## Done when
Every top job in the brief has requirements; every `must` has at least 2 acceptance checks; no requirement lacks a source or an `Outcome:` line; every outcome in the brief is served by at least one requirement or raised as a `Q-xx`; no acceptance check restates a task budget differently from `00_strategy.md`; the counts in the coverage check are true because you counted them.

## Bad versus good
- Bad: "The booking page should be fast and user-friendly." Good: "R-014 A patient can book an appointment from the home screen within T1's budget (00_strategy.md). Acceptance: starting on the home screen, the booking is confirmed within T1's budget, counted in taps."
