---
name: incremental-implementation
description: Use for a multi-file change with no written plan - build in thin slices, each tested and committed. With a plan file, use executing-plans or subagent-driven-development.
---
# Incremental Implementation

Loop per slice: implement the smallest complete piece, test, verify (build, types, lint, behavior), commit, move on. Never write more than ~100 lines without running tests.

- **Slicing:** vertical (one path through DB, API and UI) by default. Contract-first when backend and frontend run in parallel. Riskiest piece first when uncertain.
- **Simplest thing that works.** Three similar lines beat a premature abstraction. No speculative options.
- **Scope:** touch only what the task needs. List unrelated issues under "Noticed, not touching" instead of fixing them.
- One logical change per commit. Keep the build green between slices. Refactors go in separate commits from features.
- Put unfinished user-facing work behind a flag. Default to safe, opt-in behavior. Keep each slice revertable (migrations get rollbacks).
- Don't re-run a passing command on unchanged code.

Final gate: `references/shared/definition-of-done.md`.
