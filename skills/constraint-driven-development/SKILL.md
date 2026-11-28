---
name: constraint-driven-development
description: Use when a project has no written quality bar, user asks for quality gates/standards, or before autonomous runs - writes CONSTRAINTS.md with enforced checks and guards it from being lowered.
disable-model-invocation: true
---
# Constraint-Driven Development

Write this project's quality bar down, with numbers and a command behind each one, so agents can't quietly lower it. The interview needs a live user. If CONSTRAINTS.md already exists, follow it.

1. **Detect before you ask:** stack, test runner, linters, current coverage, CI, agent harness. Report it in two lines.
2. **Ask four questions, one at a time, each with a guess and a default:**
   1. Which dimensions beyond the floor? Coverage, security, performance, a11y, architecture. Default: coverage and security. Performance and a11y need a URL.
   2. Block or warn? Default: block on the floor, warn on the rest for two weeks.
   3. Target numbers, or measure and hold? Default: measure and hold (ratchet).
   4. Slowest acceptable check? Default: 90s at task end, unlimited in CI.
3. **Write CONSTRAINTS.md** at the repo root:
   - **Floor:** no new suppressions (`@ts-ignore`, `eslint-disable`, `noqa`, `type: ignore`), no stubs or empty `catch`, no unexplained skipped or deleted tests, no secrets, and the file is never weakened to make a change pass.
   - **Enforced:** a table of dimension, rule, checked-by command, and where it runs.
   - **Measured, not yet enforced:** today's value and its direction.
   - **Exceptions:** id, rule, path, reason, owner, expiry.

   Add to AGENTS.md and CLAUDE.md: `Read CONSTRAINTS.md before writing code. Do not weaken it to make a change pass.`
4. **Install real tools** and wrap them in `check:fast`, `check:task` and `check:full` scripts:

   | Dimension | Tool |
   |---|---|
   | Types | `tsc --noEmit`, mypy |
   | Lint | the existing config |
   | Coverage | vitest or jest coverage, pytest-cov. Intersect the lcov with `git diff`; don't run the suite twice. |
   | Code security | semgrep |
   | Secrets | `gitleaks dir . --redact` (redact is mandatory) |
   | Dependencies | osv-scanner |
   | Performance | Lighthouse, size-limit |
   | Accessibility | axe |
   | Architecture | dependency-cruiser |
   | Mutation | Stryker, scoped to changed files |

   semgrep and axe can exit 0 on findings, so use `scripts/quality-gate.mjs`. Prove each gate fails on a known violation and passes on clean code.
5. **Place checks by cost and scope them to the diff:**
   - per edit: under 5s (types, lint, secrets, floor)
   - task end: under 90s (related tests, changed-line coverage)
   - review: everything plus the guards
   - CI: the rest
6. **Guard the bar.** In every diff, look for: thresholds lowered or checks removed, `.skip` added or tests deleted or weakened, new suppressions, stubs or empty catches or TODOs, new exceptions. Tightening can be quiet; loosening must be loud. Include at least one external check (axe, osv, Lighthouse), not only your own suite. Floor checker: `references/floor-guard.md`.
7. **Ratchet** when there's no target: record today's value and refuse to go backwards (0.5% tolerance).

**Defaults:**
- changed-line coverage ≥80%
- mutation score ≥60%
- no dependency vulnerabilities at high or above
- LCP ≤2500ms, CLS ≤0.1
- zero critical or serious axe violations
- exceptions expire after 90 days

Give every number a reason.
