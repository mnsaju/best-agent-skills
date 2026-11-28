---
name: receiving-code-review
description: Use when handling review feedback - verify each point against the code before changing anything.
---
# Receiving Code Review

Read everything, restate it, check it against the codebase, then fix or push back. Do one item at a time and test each.

- If any item is unclear, ask about it before implementing **any** item, because the items may be linked.
- For external reviewers, check: is it correct for this stack, does it break something, why does the current code exist, does it clash with the user's decisions? If it's unverifiable, say what you'd need.
- For "do it properly" suggestions, grep for real usage first. If nothing uses it, propose removing it instead.
- Order: blocking or security issues, then quick fixes, then complex fixes.
- No performative agreement or thanks ("You're absolutely right!"). Say "Fixed: <what>", or give technical pushback. If you were wrong, say so in one line and fix it.
- Reply to GitHub inline comments in their thread: `gh api repos/{o}/{r}/pulls/{pr}/comments/{id}/replies`.
