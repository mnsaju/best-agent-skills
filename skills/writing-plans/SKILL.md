---
name: writing-plans
description: Use with a spec or requirements for a multi-step task, before touching code - write a task-by-task TDD plan.
---
# Writing Plans

Write for an engineer who has never seen the codebase. Save to `docs/plans/YYYY-MM-DD-<feature>.md` unless the user says otherwise. If the spec spans independent subsystems, write one plan per subsystem.

**Header:** Goal (one sentence), Architecture (2-3 sentences), Tech stack, Spec path, then:
- **Global constraints:** the spec's project-wide rules, values copied exactly.
- **Review focus:** the 5 inputs or failure modes most likely to hurt a user that no task tests yet. Each gets a test inside the task that owns that code.
- Name the recommended executor and use `- [ ]` for steps.

**File map first:** list each file to create or modify and its one job. Group files that change together.

**Tasks:** use the heading `### Task N: <title>` with a number for N. Each task is the smallest unit with its own test cycle that a reviewer could reject on its own. Fold setup and docs into the task that needs them. Each task has:
- Files: create, modify (`path:lines`), test.
- Interfaces: what it consumes and produces, with exact signatures.
- Steps: write the failing test (code, exact values), run it and expect FAIL (command plus expected output), implement `name(args) -> Type` in a named file (a body only for an algorithm the tests don't pin down), run it and expect PASS, commit.

Each step must allow exactly one reasonable implementation. Never write "TBD", "handle edge cases" or "add validation". A plan longer than the code it describes is too long.

**Self-review:** every spec requirement maps to a task; names and types match across tasks; the review-focus items are tested; the length is proportionate. Fix problems in place.

**Handoff:** link the plan for approval. Default to executing-plans with one final review. Recommend subagent-driven-development for security-sensitive work, migrations, public APIs or other high-risk logic. Honor the user’s choice.
