---
name: requesting-code-review
description: Use after each plan task, after a major feature, or before merging - dispatch a reviewer subagent on the diff.
---
# Requesting Code Review

Give the reviewer crafted context, never your session history.

1. `BASE_SHA=$(git merge-base origin/main HEAD)` (or `HEAD~1`); `HEAD_SHA=$(git rev-parse HEAD)`.
2. Dispatch a general-purpose subagent with [code-reviewer.md](code-reviewer.md), filling `{DESCRIPTION}`, `{PLAN_OR_REQUIREMENTS}`, `{BASE_SHA}`, `{HEAD_SHA}`.
3. Fix Critical now, Important before continuing, note Minor. If the reviewer is wrong, push back with code or tests as proof.

Never skip review because the change is "simple". Don't review the diff yourself in place of the subagent: it burns coordinator context.
