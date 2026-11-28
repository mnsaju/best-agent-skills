---
name: dispatching-parallel-agents
description: Use with 2+ independent investigations or failures that share no state and have no written plan - one subagent per domain, in parallel. Plan tasks go to subagent-driven-development.
---
# Dispatching Parallel Agents

Use when failures have different root causes and touch different files. Don't use it when they're related, when exploration is still needed, or when agents would edit the same files.

1. Group the work by independent domain (one test file or subsystem each).
2. Write one self-contained prompt per domain: scope, goal, pasted errors and test names, constraints ("don't touch other code", "no timeout bumps"), expected return (root cause plus changes).
3. Send all dispatches in **one response** so they run in parallel.
4. On return: read each summary, check for overlapping edits, run the full suite, spot-check the diffs.
