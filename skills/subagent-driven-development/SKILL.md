---
name: subagent-driven-development
description: Execute a high-risk plan or an explicit request for delegated implementation with per-task review.
---
# Subagent-Driven Development

Per task: a fresh implementer subagent, then a task review (spec compliance plus quality). At the end: one whole-branch review. Run continuously, without check-ins, and narrate at most one line between calls.

**Rulings, not stalls:** the spec is the authority. Decide conflicts yourself and log each as `Ruling: <decision> — <why> — <cost if wrong>`. Stop and ask only for: destructive or irreversible actions, security-sensitive actions, external side effects (a merge, a push, a publish), or a hopelessly broken plan.

**Setup:**
- Use a worktree (best-skills:using-git-worktrees). Never work on main without consent.
- `bash scripts/sdd-workspace PLAN_FILE` (absolute path) prints the plan's workspace. The ledger is `<workspace>/progress.md`.
  - If it exists, read `references/resuming.md` first.
  - Otherwise create it with the first line `# SDD ledger — plan: <path>`.
  - Trust the ledger and `git log` over your memory.
- Read the plan and spec once, and make a todo per task.
- Run the conflict scan in `references/preflight.md`.

**Models:** always specify one explicitly.
- Complete code in the plan, or a single-file fix → cheapest.
- Multi-file or judgment work → standard.
- Architecture work, or the final review → most capable.
- Reviewers: mid-tier at minimum.
- Fix rounds 4-5: one tier above the stuck implementer.

**Task loop:** never run implementers in parallel. For small edits of the same shape, see `references/batching.md`. Hand over artifacts and templates as files, not pasted text: the prompt is `Read <this skill's dir>/<template>.md and follow its prompt block, with:` plus each placeholder's value. Set the description and model yourself.
1. **Dispatch the implementer:**
   - Record BASE (`git rev-parse HEAD`), then run `bash scripts/task-brief PLAN_FILE N`.
   - Values for `implementer-prompt.md`: task name, working directory, where the task fits, the brief path ("your requirements, exact values verbatim"), interfaces from earlier tasks, your resolution of any ambiguity, and the report path `task-N-report.md`.
   - Paste no prior history. Implementers never spawn subagents.
   - Record the agent id, because fix rounds 1-3 resume it.
2. **Report:**
   - DONE → review.
   - DONE_WITH_CONCERNS, NEEDS_CONTEXT or BLOCKED → follow `references/handling-reports.md`.
   - Answer any questions fully.
3. **Review:**
   - Run `bash scripts/review-package PLAN_FILE BASE HEAD` (BASE, never `HEAD~1`).
   - The reviewer (`task-reviewer-prompt.md`) gets the brief, the report, the package, and the verbatim global constraints.
   - Don't pre-judge findings ("don't flag…") and don't ask for test re-runs.
   - Both verdicts are required.
   - For "⚠️ Cannot verify" items, see `references/cannot-verify.md`.
4. **Fix loop:** triggered by spec ❌, any Critical or Important finding, or a confirmed gap. Re-read `references/fix-loop.md` every round; it has the caps, the breaker and the ledger lines.
5. **Complete:** log `Task N: complete (commits a..b, review clean)` or `… <K> parked`. Never advance with open Critical or Important findings that are neither fixed nor parked.

**Waiting:** keep doing local work while subagents run. When idle, wait in 5-10 minute stretches, post a line of status, and chase silent children. Never poll on short timeouts.

**Final:** follow `references/final-review.md`.
