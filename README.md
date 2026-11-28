# best-agent-skills

A curated set of 38 skills for coding agents, taken from six popular repos. When two repos had a skill for the same job, only one was kept, and links between skills were changed to point at the kept one.

## Install (Claude Code)

```bash
claude plugin marketplace add <path-or-git-url-of-this-repo>
claude plugin install best-skills@best-skills
```

Other agents: copy any `skills/<name>/` folder into your agent's skills directory.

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

`agents/` contains the reviewer subagents that some agent-skills skills call.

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

The full license texts are in `licenses/`. Skills from anthropics/skills also include their own `LICENSE.txt`. Each `SKILL.md` was condensed to its essential steps, commands, thresholds and file pointers to save tokens; reference files, scripts and assets are unchanged. Links that said `superpowers:` now say `best-skills:`, and links to dropped duplicates point at the kept skill. The full original `claude-api` guide is in `skills/claude-api/shared/quick-reference.md`.
