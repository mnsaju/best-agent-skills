---
name: finishing-a-development-branch
description: Use when implementation is done and tests pass - verify, offer merge/PR/keep, execute, clean up safely.
---
# Finishing a Development Branch

1. **Run the full suite.** If it fails, report and stop.
2. **Detect** (before any `cd`): `GIT_DIR`, `GIT_COMMON` (as in using-git-worktrees), `WORKTREE_PATH=$(git rev-parse --show-toplevel)`. Detached HEAD means an externally managed workspace with no merge option.
3. **Confirm the base branch** if it isn't already known.
4. **Offer exactly this menu and wait:** 1) Merge into `<base>` locally 2) Push and open a PR 3) Keep as is. On detached HEAD, offer only 2 and 3.
5. **Execute:**
   - Merge: `cd` to the main root (`git -C "$(git rev-parse --git-common-dir)/.." rev-parse --show-toplevel`), `git checkout <base> && git pull && git merge <branch>`, run the tests. If they're red, stop and leave everything in place. If green, clean up (step 6), then `git branch -d <branch>`.
   - PR: `git push -u origin <branch>` (detached: `git push origin HEAD:refs/heads/<new>`). Open the PR with the forge CLI following the repo template, report the URL, and keep the worktree.
   - Keep: report the branch and path.
   - Discard happens only on an explicit request. List the branch, commits and path, and require the typed word `discard`. Then clean up and `git branch -D`.
6. **Clean up** only worktrees under `.worktrees/` or `worktrees/`: `git worktree remove "$WORKTREE_PATH" && git worktree prune`. If removal is refused, show `git status --porcelain -uall` and ask whether to commit, move or delete those files. Never use `--force` on your own. Leave other worktrees to the host.

Never force-push unless asked. A rejected push means the remote moved, so investigate.
