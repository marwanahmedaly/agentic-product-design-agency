# Trial 1 (department v1) vs Trial 2 (v2) - SIMULATED client, same brief

## Verdict
v2 produced a broader and better-checked design, and reports its own gaps more reliably. It did not produce a finished one: 3 MAJOR defects remain, and trial 1 also ended unfinished (an open Arabic BLOCKER).

| Measure | Trial 1 | Trial 2 | Comparable? |
|---|---|---|---|
| Screens / flows | 21 / 7 | 33 / 28 | flow counting may differ |
| Requirements (must) | 84 (49) | 93 (62) | yes; coverage 87/93 in T2 |
| Arabic | 3 of 21 screens, BLOCKER open | all 33 screens, provisional | yes |
| Visual quality | ~6/10, lead's own sample of 4 screens | 7.1/10, visual-critic, 22 screens re-viewed (6.6 first full pass) | **no**: different judge and rubric |
| Accessibility last state | round 2: 0B / 2M (fixed, not re-audited) / 14m | one audit: 0B / 7M / 11m, then fixes, no re-audit | **no**: T2 has no second audit |
| Re-walk after last fix round | not done | done (partial coverage) | yes |
| Open at end | Arabic BLOCKER; unverified fixes | 0 BLOCKER; 3 MAJOR (W-100, W-102, V-49) | roughly |
| Blind test | 10/10 | 10/10 | different questions; docs only; no signal |
| Designer fix claims found wrong on first check | about 7 of 25 | about 7 of 61 checked items | rough: counting basis differs |
| Task budgets | not set | 5/5 (simulated) | new in v2 |

## What the v2 changes did
- Helped: hero screens first (pattern defects caught on 3 screens, not 21); visual-critic (7 visual majors found and fixed that v1 had no role to find); mandatory re-walk (found 2 MAJOR that would have shipped unseen); task budgets and strategy; Arabic checked by the linter.
- Not solved: fix rounds still expose or introduce new majors; ui-designer cannot see its own work (no browser); QA and ui agents hit turn limits (twice QA stopped without a report); static mockups need much script to fake state, which causes most late defects; the two-round cap ends with majors open.
- Cost: heavy, and about three times trial 1 for subagents (see Cost below); usage limits interrupted the run.

## Cost (subagent token usage)
Corrected 2026-12-04, after the trials. An earlier version of this file said trial 2 reported "about 4.3 million subagent tokens" in the resumed session and that trial 1 was not recorded. That figure added up only the size of each task's final turn (the `subagent_tokens` field in task notifications), not consumption. The figures below are recounted from the saved session records with `tools/agent-monitor`, counting each model message once.

| Subagent usage | Trial 1 | Trial 2 | T2 / T1 |
|---|---|---|---|
| Agent tasks | 20 | 31 | 1.6x |
| Output tokens | 0.90M | 1.85M | 2.1x |
| New input (mostly cache writes) | 2.76M | 7.55M | 2.7x |
| Cache re-reads (billed at a lower rate) | 44.5M | 136.0M | 3.1x |
| **Total processed** | **48.1M** | **145.4M** | **3.0x** |

- Trial 2 by session: 10 tasks and 20.1M in the earlier session, 21 tasks and 125.4M in the resumed session.
- Trial 2 includes the stopped Opus 5.5 retry (2.5M processed); every other counted task ran on Sonnet 5.5.
- Not counted: the lead (main) sessions, the shared interview run, an aborted headless lead start before trial 1, one general-purpose research task just before trial 1 (0.25M) and the web-fetch tasks used while building the department. So neither column is a full trial cost.
- No money figure is given: rates were not checked. The totals are not a like-for-like efficiency measure, because trial 2 had a larger scope.

## Fairness
Same interview outputs reused. Agent transcripts show trial 1 and the early trial 2 agents on claude-sonnet-5-5, and later runs were launched on Sonnet. One Opus 5.5 hero-QA retry was stopped before writing a report. The lead session itself ran partly on Opus 5.5 earlier in trial 2. Scope grew in T2 (all-screen Arabic, new requirements), so counts are not like for like. One run each: no evidence of repeatability. v1 agent definitions were not snapshotted.

## Suggested next department changes
1. Give ui-designer a browser check step, or add a QA smoke walk inside each fix round.
2. Require a data-consistency pass for carried values (the source of W-72, W-100, W-102).
3. Split QA briefs by flow group with a write-report-early rule.
4. Score trial 1 with visual-critic and re-audit trial 2 accessibility so those two rows become comparable.
