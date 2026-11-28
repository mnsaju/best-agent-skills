# best-agent-skills

A curated set of 38 skills for coding agents, taken from six popular repos. When two repos had a skill for the same job, only one was kept, and links between skills were changed to point at the kept one.

## Install (Claude Code)

```bash
claude plugin marketplace add mnsaju/best-agent-skills
claude plugin install best-skills@best-skills
```

## Install (Codex)

Codex reads user skills from `~/.codex/skills` (per repo: `.agents/skills`). From the repository root:

```bash
mkdir -p ~/.codex/skills && cp -R skills/* ~/.codex/skills/ && cp -R agents ~/.codex/
```

Restart Codex to pick up new skills.

## Install (OpenCode)

OpenCode reads global skills from `~/.config/opencode/skills` (per project: `.opencode/skills`). From the repository root:

```bash
mkdir -p ~/.config/opencode/skills && cp -R skills/* ~/.config/opencode/skills/ && cp -R agents ~/.config/opencode/
```

OpenCode also reads `.claude/skills`, so a Claude Code project copy works there too.

## Other agents

For other agents, copy the skills you use into the same skills directory, preserving folder names. For planning and execution, copy these siblings together (Bash, from the repository root, with `agent_skills_dir` set to your agent’s existing skills directory).

```bash
cp -R skills/{writing-plans,executing-plans,subagent-driven-development,requesting-code-review,using-git-worktrees,test-driven-development,systematic-debugging,verification-before-completion,finishing-a-development-branch} "$agent_skills_dir/"
```

Both execution modes share scripts from `subagent-driven-development` and the reviewer prompt from `requesting-code-review`. For workflows that reference `../../agents/`, preserve the repository’s sibling `skills/` and `agents/` layout.

## List active skills

**Claude Code:** `/skills` in a session; `claude plugin list` shows installed plugins and whether each is enabled; `jq .skillOverrides ~/.claude/settings.json` shows hidden skills.

**Codex:** `/skills` (or `$` to pick one) in a session; on disk: `ls ~/.codex/skills .agents/skills`. Disabled ones are the `enabled = false` entries in `~/.codex/config.toml`.

**OpenCode:** ask "what skills do you have?"; on disk: `ls ~/.config/opencode/skills .opencode/skills .claude/skills`.

## Disable or remove

**Claude Code:** `claude plugin disable best-skills@best-skills` (undo with `enable`; remove with `uninstall`). For one skill, add it to `skillOverrides` in `~/.claude/settings.json`: `"off"` hides it entirely, `"user-invocable-only"` keeps `/name` but stops automatic use.

```json
"skillOverrides": { "best-skills:brainstorming": "off" }
```

**Codex:** delete the skill's folder from `~/.codex/skills`, or disable it in `~/.codex/config.toml`, then restart Codex:

```toml
[[skills.config]]
path = "~/.codex/skills/brainstorming/SKILL.md"
enabled = false
```

**OpenCode:** delete the skill's folder from `~/.config/opencode/skills` (and any project copy in `.opencode/skills` or `.claude/skills`).

## What's inside

| Area | Skills | From |
|---|---|---|
| Ideas and specs | brainstorming, interview-me, spec-driven-development, constraint-driven-development | superpowers, agent-skills |
| Planning and running work | writing-plans, executing-plans, subagent-driven-development, dispatching-parallel-agents, incremental-implementation, context-engineering | superpowers, agent-skills |
| Code quality | test-driven-development, systematic-debugging, verification-before-completion, doubt-driven-development, code-simplification, source-driven-development | superpowers, agent-skills |
| Review and git | requesting-code-review, receiving-code-review, using-git-worktrees, finishing-a-development-branch, git-workflow-and-versioning, changelog-generator | superpowers, agent-skills, awesome-claude-skills |
| Design and build | api-and-interface-design, frontend-ui-engineering, accessibility-engineering, design-taste-frontend, webapp-testing | agent-skills, taste-skill, anthropics/skills |
| Security | security-and-hardening (while writing code), security-audit (full audit) | agent-skills, cloudflare |
| Running in production | performance-optimization, observability-and-instrumentation, ci-cd-and-automation, shipping-and-launch, deprecation-and-migration, documentation-and-adrs | agent-skills |
| Building for agents | skill-creator, mcp-builder, claude-api | anthropics/skills |

`agents/` has audit subagents (accessibility, security, tests, web performance). The code reviewer is `skills/requesting-code-review/code-reviewer.md`.

`security-audit`, `shipping-and-launch`, `constraint-driven-development` and `doubt-driven-development` load only when you call them (for example `/best-skills:security-audit`), so their descriptions cost nothing in other sessions. `claude-api`, `skill-creator` and `code-simplification` are the same: Claude Code already has `claude-api`, `/simplify` and (with a claude.ai account) `skill-creator`, so these copies stay out of the way unless you call them.

## Duplicates removed

| Kept | Dropped |
|---|---|
| superpowers `test-driven-development` | agent-skills `test-driven-development` |
| superpowers `systematic-debugging` | agent-skills `debugging-and-error-recovery` |
| superpowers `writing-plans` | agent-skills `planning-and-task-breakdown` |
| superpowers `requesting-code-review` | agent-skills `code-review-and-quality` |
| superpowers `brainstorming` | agent-skills `idea-refine` |
| anthropics `skill-creator` | superpowers `writing-skills` |
| anthropics `webapp-testing` | agent-skills `browser-testing-with-devtools` |
| taste-skill | anthropics `frontend-design` |
| (none) | superpowers `using-superpowers` and agent-skills `using-agent-skills` (these only load the original plugins) |

Left out on purpose: the document skills (docx, pdf, pptx, xlsx) and the art, brand and GIF skills, because they aren't for coding. Also left out: Composio's 800+ app-automation skills, which need a Composio account.

## Sources and licenses

| Source | License |
|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT (photo credits are inside its assets) |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | MIT |
| [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | Apache-2.0 |

The license texts and notices are in `licenses/`; the Composio notice names the source commit. Skills from anthropics/skills also include their own `LICENSE.txt`.

Changes from the sources: each `SKILL.md` was condensed to its steps, commands, thresholds and file pointers, and some descriptions were reworded so overlapping skills don't trigger together. `superpowers:` links became `best-skills:`, links to dropped skills point at the kept one, and references to slash commands that only exist in the source repos were removed. The two code-reviewer prompts were merged into one (severities Critical / Important / Minor), and `requesting-code-review` now reviews per batch instead of per task. The full original `claude-api` guide is archived in `skills/claude-api/shared/quick-reference.md`.
