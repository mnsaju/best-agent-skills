---
name: verification-before-completion
description: Use before claiming anything is done, fixed or passing, and before commit/PR - run the proving command first.
---
# Verification Before Completion

**No completion claim without fresh evidence from this turn.**

Gate: name the command that proves the claim, run it in full, read the output and exit code, then state the result with that evidence. If it fails, report the real status.

| Claim | Needs | Not enough |
|---|---|---|
| Tests pass | test output, 0 failures | earlier run, "should pass" |
| Build works | build exit 0 | lint passing |
| Bug fixed | original symptom re-tested | code changed |
| Regression test | fails with fix reverted, passes with it | passes once |
| Agent finished | diff shows the change | agent says success |
| Requirements met | each item checked against plan | tests green |

Stop signs: "should", "probably", "seems", or "Done!" before running anything.
