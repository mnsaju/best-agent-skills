---
name: spec-driven-development
description: Use when starting a new project, feature, or significant change with no spec - writes and gets approval for a spec before any code.
---
# Spec-Driven Development

Gated: Specify → Plan → Tasks → Implement. The human approves each gate. Skip it for unambiguous small fixes.

**Phase 0, scope check (exception only):** if the ask bundles independently testable capabilities, propose a capability map first: a table of modules with stable kebab-case ids, one-way dependencies and a build order. Get it approved, then run the phases per module in dependency order.

**Phase 1, Specify:**
- List your assumptions first. Never fill in ambiguity silently.
- Turn vague goals into measurable success criteria.
- Cover six areas:
  1. Objective: what, why, the user, success.
  2. Commands: full commands, e.g. `npm test -- --coverage`.
  3. Project structure.
  4. Code style, with one real snippet.
  5. Testing strategy.
  6. Boundaries: Always / Ask first / Never.
- Label it with a version (`# Spec: X — V1`) and keep an **Out of Scope (Deferred)** list.
- If the project already uses OpenSpec or a similar tool, use its format instead of `SPEC.md`.
- **After saving:** summarize it, list open questions, ask for approval, and **stop your turn**. No planning or code in the same turn.

**Phase 2, Plan** (via `writing-plans`, saved to `tasks/plan.md`): components and dependencies, order, risks, what can run in parallel, checkpoints.

**Phase 3, Tasks:** one session each, with acceptance criteria and a verify step, ordered by dependency, touching at most ~5 files.

**Phase 4, Implement:** one task at a time with `incremental-implementation` and `test-driven-development`.

**Keep it alive:** update the spec before changing the design or scope, commit it, and link it from PRs. A change to a shipped feature gets a delta spec (`SPEC-<change>.md`) through the same gates, folded back into the original once it ships.
