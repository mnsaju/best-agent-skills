---
name: documentation-and-adrs
description: Use when recording an architecture decision (ADR), documenting a public API or README, or checking whether docs have drifted from code.
---
# Documentation and ADRs

Document the *why*: context, constraints, trade-offs. Skip anything the code already makes obvious.

**ADRs** are for decisions that are expensive to reverse: framework, schema, auth, API style, infra.
- First match the repo's existing convention (location, format, numbering, headings). If none exists, use `docs/decisions/NNNN-title.md` with these sections: Status (proposed, accepted, superseded by NNNN), Date, Context, Decision, Alternatives considered (with why rejected), Consequences.
- Never delete an ADR. When a decision changes, write a new one that supersedes it.

**Inline:** comment the why and known gotchas, never the what. Delete commented-out code. Public APIs get typed doc comments (params, returns, throws, example). REST APIs get an OpenAPI spec.

**README:** what it is, quick start, commands, architecture overview, config and env, how to contribute. Keep the changelog per release (Added, Changed, Fixed). Keep CLAUDE.md, rules files and specs current for agents.

**Prose edits:** keep every name, number, command, path, caveat and trade-off. Cut filler and hype. Never invent claims. Diff against the original and restore anything lost.

**Drift:** decide from git, not from how confident the doc sounds. Compare `git log -1 --format=%H -- <doc>` with the code's last change. If the code changed after the doc, the doc is suspect. If the order is unknowable (divergent branches, a rebase, a shallow clone), say "can't tell" and never call the doc current. To fix a doc that has a change log, append a dated entry and never rewrite old ones.
