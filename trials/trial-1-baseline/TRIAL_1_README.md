# Trial 1 (baseline) - Nile Express ERP core slice - SIMULATED client
Snapshot taken 2026-12-04 before the department upgrade was exercised. Department version: v1 (10 agents). Copied verbatim from `workspace/` (58 files, diff-verified identical). `_runs/` holds raw run logs. `_linter_v2_snapshot.py` is the v2 linter, kept only so the baseline can be re-linted.
NOTE: the v1 agent and skill definitions were edited in place when v2 was built and were not snapshotted; the v1->v2 changes are listed in the v2 summary in the session and README.

## Baseline numbers (from 99_final_report.md)
- Screens 21, requirements 84 (49 must), copy keys 608, flows 7, pattern cards 8
- Lint 0 errors (v2 linter also 0)
- A11y round 2: 0 BLOCKER / 2 MAJOR / 14 MINOR (FAIL); round 1: 0/5/16
- QA regression: clerk+manager 18/25 earlier defects fixed (2 new MAJOR); courier 11/16 (1 new MAJOR)
- Fix round 2: 9 fixed, 2 partly, 2 not fixed; designer 'fixed' claims wrong ~7 of 25 on first check
- Blind test 10/10 (docs only)
- Visual quality (lead's own sample of 4 screens): ~6/10, no agent judged visuals
- Re-walk after last fix round: NOT done; flows not completable by clicks: S-20 ticks (W-301)
- Arabic 3 of 21 screens, never native-reviewed
- Process: several rate-limit pauses; two fix rounds; the run spanned two calendar days (2026-12-03 to 12-04)
