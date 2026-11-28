---
name: using-git-worktrees
description: Use before feature work or plan execution that needs an isolated workspace - detect, then native tool, then git worktree.
---
# Using Git Worktrees

**0. Detect.** `GIT_DIR=$(cd "$(git rev-parse --git-dir)" && pwd -P)`; `GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" && pwd -P)`. If they differ and `git rev-parse --show-superproject-working-tree` prints nothing, you're already in a worktree, so skip to step 2. (If it prints a path, you're in a submodule; treat it as a normal repo.) Otherwise, unless the user's instructions already state a preference, ask before creating one. If they decline, work in place.

**1. Create.** Use a native tool if you have one (`EnterWorktree`, `/worktree`, `--worktree`). Raw git behind the harness's back leaves state it can't see. Fallback directory: the dir in the user's instructions, else an existing `.worktrees/` or `worktrees/`, else `.worktrees/`. Make sure it's ignored (`git check-ignore -q <dir>`); if not, add it to .gitignore and commit. Then `git worktree add "<dir>/<branch>" -b <branch>`. If the sandbox blocks this, say so and work in place.

**2. Set up.** Install deps for whatever the project uses (`npm install`, `cargo build`, `pip install -r requirements.txt`, `poetry install`, `go mod download`).

**3. Baseline.** Run the test suite. If it fails, report and ask whether to continue. If it passes, report the path and test count.
