---
name: doubt-driven-development
description: Use before committing to a non-trivial decision (branching logic, cross-boundary change, unverifiable invariant, irreversible action) to get a fresh-context adversarial review.
---
# Doubt-Driven Development

Only for non-trivial decisions. Skip mechanical edits, clear instructions, reads, one-liners, or when the user wants speed. Run this from the main session; never add it to a persona's `skills:` (see `references/shared/orchestration-patterns.md`).

1. **CLAIM:** state the decision in 2-3 lines. If you can't, you have a vibe, not a decision.
2. **EXTRACT:** pull out the smallest reviewable unit: the diff or function, or the proposal plus its constraints. Strip your reasoning but keep the contradicting evidence.
3. **DOUBT:** spawn a fresh-context reviewer with ARTIFACT + CONTRACT only, **never the CLAIM**. The prompt is adversarial: "Find what's wrong, unsafe, or unproven", not "is this good?". This framing overrides the persona's default.
   - **Cross-model (interactive):** always offer a second opinion (Gemini CLI, Codex CLI, manual, or skip).
     - If they pick a CLI: check `which` and `--version`, and confirm the invocation with the user.
     - Pass the artifact via stdin or a heredoc, never a shell-quoted argument, in a read-only sandbox.
     - If it fails, say so. Never fall back silently.
   - **Non-interactive:** skip, and announce "Cross-model skipped: non-interactive context." Never run an external CLI without authorization.
4. **RECONCILE:** re-read the artifact for each finding. Classify in this order:
   - contract misread → fix the contract
   - valid → change the artifact and loop
   - valid trade-off → document it
   - noise → note it

   A fresh reviewer can be wrong, but if nothing is ever "valid", that's doubt theater.
5. **STOP:** when only trivial findings remain, after 3 cycles (then escalate to the user), or when the user says ship. If 3 cycles feels too few, the artifact is too big: decompose it.
