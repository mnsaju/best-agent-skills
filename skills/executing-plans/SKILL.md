---
name: executing-plans
description: Use when executing an implementation plan inline as the implementer yourself (user chose inline, or no subagent tool) - TDD per task, one final fresh review.
---
# Executing Plans

Do every task yourself in this session, with one fresh review of the whole branch at the end. The plan did the thinking: execute it exactly. Don't pause between tasks, and narrate at most one line between tool calls. If your platform's tool names differ, see `references/<platform>-tools.md`.

**Rulings, not stalls:** the spec is the authority. Decide conflicts yourself and log each in the ledger as `Ruling: <decision> — <why> — <cost if wrong>`. Stop and ask only for: irreversible or destructive actions, security-sensitive actions, external side effects (a merge, a push to a shared branch, a publish), or a plan so broken that every path is a guess.

**Setup:**
- Work in a worktree (best-skills:using-git-worktrees). Never work on main without consent.
- Run `../subagent-driven-development/scripts/sdd-workspace PLAN_FILE` by its absolute path to get the workspace directory. The ledger is `<workspace>/progress.md`, and its first line is `# SDD ledger — plan: <path>`.
  - If the ledger exists and names this plan, tasks with `Task N: complete` are done. Trust the ledger and `git log` over your memory.
  - If it names a different plan, leave it alone.
- Read the plan and the spec once, and make a todo per task.
- Load best-skills:test-driven-development now.
- Pre-flight: for each task that consumes another task's output, log a row of what's produced versus what's consumed, plus a ruling on any conflict. If no tasks share anything, log `Pre-flight: no shared interfaces`.

**Per task:**
1. `scripts/task-start PLAN_FILE N` prints the brief path and BASE. Always read the brief.
2. Follow the steps in RED-GREEN order and watch each test fail first. Compare every `Expected:` line with the real output:
   - match → next step
   - code wrong → best-skills:systematic-debugging
   - plan wrong → make the smallest spec-satisfying change and log `Task N: Ruling: …`
3. Before marking it done, check with evidence: every named test ran, the final run passed, every Expected was compared, every deviation has a ruling (best-skills:verification-before-completion).
4. `scripts/task-done PLAN_FILE N BASE -- <test cmd>` runs the tests and, only if they pass, appends `Task N: complete (commits a..b, tests: …)`.

Redirect long output to workspace files and read the tail. Do ledger updates in the same call as the commit.

**Final review:**
- Run `../subagent-driven-development/scripts/review-package PLAN_FILE MERGE_BASE HEAD`.
- Dispatch a reviewer on the most capable model, named explicitly, using `../requesting-code-review/code-reviewer.md`. Give it the package, the plan and spec paths, the plan's Review Focus, and a pointer to the rulings.
- With no subagent tool, review it yourself. Log `Final review: self-review (no subagent tool)` and say so in your final message.
- Grade findings by their effect on users:
  - Critical and Important: fix in ONE pass. For each, a reproducing test RED→GREEN, then a full green suite. Log `Final: fixed …`. No re-review.
  - Minor: log `Final: minor (deferred): …`.
  - Declined findings become `Final: Ruling: …`.

**Finish:** the final message lists every "Rulings I made" (with the cost if wrong) and every "Deferred minors". Delete this plan's workspace, then run best-skills:finishing-a-development-branch.
