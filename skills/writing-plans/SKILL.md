---
name: writing-plans
description: Use with a spec or requirements for a multi-step task, before touching code - write a task-by-task TDD plan.
---
# Writing Plans

Write for an engineer who has never seen the codebase. Save to `docs/plans/YYYY-MM-DD-<feature>.md` unless the user says otherwise. If the spec spans independent subsystems, write one plan per subsystem.

**Header:** Goal (one sentence), Architecture (2-3 sentences), Tech stack, Spec path, then:
- **Global constraints:** the spec's project-wide rules, values copied exactly.
- **Review focus:** the 5 inputs or failure modes most likely to hurt a user that no task tests yet. Each gets a test inside the task that owns that code.
- Line for executors: "Use subagent-driven-development (recommended) or executing-plans. Steps use `- [ ]`."

**File map first:** list each file to create or modify and its one job. Group files that change together.

**Tasks:** each is the smallest unit with its own test cycle that a reviewer could reject on its own. Fold setup and docs into the task that needs them. Each task has:
- Files: create, modify (`path:lines`), test.
- Interfaces: what it consumes and produces, with exact signatures.
- Steps: write the failing test (code, exact values), run it and expect FAIL (command plus expected output), implement `name(args) -> Type` in a named file (a body only for an algorithm the tests don't pin down), run it and expect PASS, commit.

Each step must allow exactly one reasonable implementation. Never write "TBD", "handle edge cases" or "add validation". A plan longer than the code it describes is too long.

**Self-review:** every spec requirement maps to a task; names and types match across tasks; the review-focus items are tested; the length is proportionate. Fix problems in place.

**Handoff:** link the plan and ask the user to review it. If they haven't already chosen how to execute it, recommend one of these with a one-line reason: **subagent-driven** (fresh implementer and reviewer per task, most thorough) or **native** (executing-plans: you implement, then one final review, cheapest).
