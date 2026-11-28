---
name: changelog-generator
description: Turn git commits since a tag or date into user-facing release notes.
---
# Changelog Generator

1. Collect commits: `git log <last-tag>..HEAD --no-merges` (or `--since`).
2. Drop internal noise: refactors, tests, CI, chores.
3. Group as Breaking, Security, Features, Improvements, Fixes.
4. Rewrite each as user benefit in plain words ("Files sync 2x faster", not "optimize sync loop").
5. Follow the repo's CHANGELOG style file or existing CHANGELOG.md format, if any. Show the draft before writing it.
