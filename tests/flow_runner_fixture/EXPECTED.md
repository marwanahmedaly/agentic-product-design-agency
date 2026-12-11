# Flow runner fixture: expected results
Serve this folder (launch config `flow-runner-fixture`, port 8783), copy `scripts/flow_runner.html` to `flow-tests/runner.html`,
and open `/flow-tests/runner.html?project=flow-runner-fixture`. Expected, at both widths (360x800, 1280x800):
- F-01 (clean): every step PASS, and its fold line PASS. Total 10 step lines + 1 fold line, all PASS.
- F-02: FAIL "expected screen S-03, got S-01" (dead button).
- F-03: FAIL "expected screen S-03, got S-02" (wrong link).
- F-04: FAIL "page scrolled from 0 to 120" (or the max scroll), the W-122 kind of bug.
- F-05: fold FAIL "below the fold: today.undated_heading".
- F-06: step 1 FAIL "control not found or not shown"; step 2 FAIL "not run: an earlier step failed".
- SUMMARY: steps 22, pass 11, fail 11.
With `?project=wrong` it must print BLOCKED and test nothing.
