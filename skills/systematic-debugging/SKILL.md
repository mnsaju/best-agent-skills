---
name: systematic-debugging
description: Use on any bug, test failure, or unexpected behavior - find root cause before proposing a fix.
---
# Systematic Debugging

**No fix without a root cause.**

1. **Investigate:** read the whole error and stack trace, reproduce it reliably, check recent changes (`git diff`, deps, config). In systems with several layers, log what goes in and out at each boundary and run once to find which layer breaks. Trace the bad value back to where it starts (`root-cause-tracing.md`).
2. **Compare:** find similar working code. Read any reference implementation in full and list every difference.
3. **Hypothesize:** "X causes it because Y." Test with the smallest single-variable change. If it's wrong, form a new hypothesis; don't stack fixes. If you don't understand something, say so.
4. **Fix:** write a failing test first (test-driven-development), make one fix at the source with no extra cleanup, then verify (verification-before-completion).

**If 3 fixes have failed, stop.** Each new symptom popping up elsewhere means the architecture is wrong. Discuss with the user before trying a fourth.

Stop signs: "quick fix for now", "just try X", several changes at once, skipping the test, fixes listed before any investigation. If the cause really is external or timing-related, document what you checked and add handling plus logging.

Techniques here: `root-cause-tracing.md`, `defense-in-depth.md`, `condition-based-waiting.md` (replace sleeps with polling), `find-polluter.sh` (find which test pollutes state).
