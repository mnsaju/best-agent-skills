---
name: code-simplification
description: Use to refactor working code for clarity without changing behavior - after a feature passes tests or when review flags complexity.
disable-model-invocation: true
---
# Code Simplification

Goal: easier to read and change, not fewer lines. Behavior stays identical: outputs, side effects, errors, edge cases.

1. **Understand first (Chesterton's fence):** what is this for, who calls it, and why was it written this way (`git blame`)? If you can't answer, don't touch it.
2. **Look for:** nesting 3+ levels deep (use guard clauses), functions over 50 lines (split them), nested ternaries, boolean flag params, repeated conditionals, vague or abbreviated or misleading names, comments that say *what*, duplicated logic, dead code, wrappers that add nothing, single-strategy patterns, redundant casts.
3. **Apply one change at a time** and run the tests after each. Keep refactors in separate commits or PRs from features. For more than 500 lines of mechanical change, use a codemod.
4. **Judge the whole result.** If it isn't clearly easier to read, revert.

**Rules:**
- Follow project conventions over your own taste.
- Prefer clarity over cleverness.
- Don't inline helpers that name a concept, don't merge unrelated logic, and keep abstractions that exist for testability.
- Stay within recently changed code unless asked to go wider.
- Never weaken error handling.
- If you had to edit a test to make it pass, you changed behavior.

**Skip it** when the code is already clean, when you don't understand it yet, on perf-critical paths, or on code about to be rewritten.
