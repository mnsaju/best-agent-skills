---
name: git-workflow-and-versioning
description: Use when committing, branching, splitting messy changes, resolving conflicts, or cutting a versioned release.
---
# Git Workflow and Versioning

- **Trunk-based:** `main` is always deployable. Branches (`feat/`, `fix/`, `chore/` plus a short name) live 1-3 days and are deleted after merge. Use flags rather than long-lived branches.
- **Commit each passing increment** as a save point. Commits are atomic (one logical change). Never mix formatting, refactors and behavior changes. Aim for ~100 lines per PR and split anything over ~1000 (see requesting-code-review).
- **Message:** `type(scope): summary` explaining the why. Types: feat, fix, refactor, test, docs, chore.
- **Before committing:** review `git diff --staged`. No secrets, debug logs, `.env`, `node_modules` or build output. Tests, lint and types pass (hooks help). Commit lockfiles and migrations.
- **After a change, summarize it:** what changed, what you deliberately didn't touch, and any concerns.
- **Parallel agents:** use worktrees (see using-git-worktrees).
- **Debugging:** `git bisect`, `git log -S`, `git blame`.
- **Never** force-push shared branches.

**Releases (anything with consumers):**
- Semver. Breaking means MAJOR, even when it's "just" behavior people relied on (Hyrum's Law).
- Use an annotated tag (`git tag -a vX.Y.Z`) as the source of truth, and derive the version from it.
- Keep a human changelog grouped as Added, Changed, Fixed, Deprecated, Removed, Security. Write the entry in the same change, and give breaking changes a migration note.
