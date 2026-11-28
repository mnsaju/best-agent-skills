---
name: requesting-code-review
description: Use at a batch boundary, after a major feature, or before merging - dispatch one reviewer subagent on the diff.
---
# Requesting Code Review

Give the reviewer crafted context, never your session history.

1. Use the package’s recorded base and head when supplied. Otherwise use the batch start (whole branch: merge base with its target) and current HEAD.
2. Dispatch a general-purpose subagent with [code-reviewer.md](code-reviewer.md), filling the description, requirements, base and head. Set `[DIFF_FILE]` to the matching package path or `none`.
3. Fix Critical now, Important before continuing, note Minor. If the reviewer is wrong, push back with code or tests as proof.

Review once per batch or at the final boundary. Review each task separately only for security, migrations, public APIs or high-risk logic. Don't review the diff yourself in place of the subagent: it burns coordinator context.
