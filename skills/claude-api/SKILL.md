---
name: claude-api
description: Use for code or questions involving the Claude API, Anthropic SDKs, Claude models or pricing; skip when another LLM provider is in use.
disable-model-invocation: true
license: Complete terms in LICENSE.txt
---
# Claude API
Start with the matching command or topic below. Consult SDK files only when the task needs language-specific code.

## Rules
- Non-Anthropic markers in the target (`openai`, `langchain_openai`, `gpt-*`, provider-neutral request) → stop and ask; never inject Anthropic calls into that file.
- Code uses the official SDK for the language; raw HTTP only if asked, a shell project, or no SDK. Never mix, never OpenAI-compatible shims.
- Verify SDK signatures against the language guide. If offline, use the bundled examples and check the code locally.
- Files over ~20K (most of `shared/`; `model-migration.md` is 340K): `grep -n '^#'` first, then Read only the sections you need (offset/limit).

## Defaults
- Model `claude-opus-5-5` unless the user names another. Adaptive thinking `thinking: {type: "adaptive"}`.
- Stream long input/output (`.get_final_message()` / `.finalMessage()`); streaming client tools get `eager_input_streaming: true`.
- `max_tokens`: ~16000 non-streaming, ~64000 streaming, ~256 classification.
- Effort: `output_config: {effort: low|medium|high|xhigh|max}` (Opus 5.5 default `medium`; set explicitly).
- Structured output: `output_config.format` / `client.messages.parse()`; strict tools: `strict: true` on the tool.

## Current API (stale priors)
- Fable, Opus 5.5, Sonnet 5.5: thinking can't be disabled (`disabled`, `budget_tokens` → 400; Sonnet 5.5 uses `{type: "between_tools"}`); forced `tool_choice` `any`/`tool` → 400 (use `auto` + instruction + `strict`).
- Prefill → 400 on all 4.6+ models.
- Web tools `web_search_20260209`, `web_fetch_20260209`; code execution `code_execution_20260521` → `bash_code_execution_tool_result`.
- Files/Skills GA: `client.files.*`, `client.skills.*`, no beta header.
- Third-party platforms: dedicated client (`AnthropicBedrockMantle`, `AnthropicFoundry`, Vertex), not `base_url`.

## Models
IDs, pricing, limits: `client.models.list()` or the live docs in `shared/live-sources.md`; `shared/models.md` may lag. Never quote them from memory.

## Auth
Unset `ANTHROPIC_API_KEY` ≠ no credentials. Run `ant auth status`; SDK/`ant` pick up profiles. Raw curl: `ant auth print-credentials --access-token` + `anthropic-beta: oauth-2025-04-20`. Only then suggest `ant auth login`. Details: `shared/anthropic-cli.md`.

## Surface
Simplest tier that works: single call → workflow (API + tools) → agent. Agent only if multi-step, worth the cost, viable, recoverable.
- Own loop / Tool Runner (`client.beta.messages.tool_runner`): Claude API + tools.
- Anthropic-hosted loop + sandbox, schedules, outcomes, multi-agent: Managed Agents (`shared/managed-agents-overview.md`, then the topical `shared/managed-agents-*.md`).
- Claude Agent SDK is a separate product; this skill doesn't generate it.

## Subcommands → read immediately and follow
| Command | File |
|---|---|
| `migrate` | `shared/model-migration.md`: intro through Step 1, then only the target model's section and checklist (confirm scope first) |
| `prompt-audit` | `shared/prompt-audit.md` |
| `upgrade` | Python: `python/claude-api/sdk-upgrade.md`. Other SDKs: official SDK changelog via `shared/live-sources.md` |
| `cost-optimize` | `shared/cost-optimization.md` |
| `build-eval` | `shared/evals/build-eval.md` |
| `hillclimb` | `shared/evals/eval-hillclimb.md` |
| `preserved-thinking-migration` | `shared/preserved-thinking-migration.md` |
| `managed-agents-onboard [quickstart\|url]` | `shared/managed-agents-onboarding*.md`, `shared/managed-agents-quickstarts/` |

## Topic guides
- Token counts: `shared/token-counting.md` (`messages.count_tokens`). Caching: `shared/prompt-caching.md`.
- Tool use: `shared/tool-use-concepts.md`. Agent design: `shared/agent-design.md`.
- Cost: `shared/cost-optimization.md`. Platforms: `shared/platform-availability.md`.
- Errors: `shared/error-codes.md`. Admin: `shared/admin-api.md`. Eval check: `shared/evals/eval-audit.md`.
- Other topics: search headings in `shared/quick-reference.md` and read the matching section only (e.g. “Thinking & Effort”, “Fast Mode”, “Provider Clients”). Current docs: `shared/live-sources.md`.

## SDK examples
Detect the project language: Python, TypeScript (also JS), Java (Kotlin/Scala), Go. Use Python for an unspecified example; clarify ambiguous project targets.
- Raw HTTP or unsupported language: matching heading in `curl/examples.md`; hosted agents: `curl/managed-agents.md`.
- SDK: under `{lang}/claude-api/`, use the matching `streaming.md`, `tool-use.md`, `batches.md` or `files-api.md` if present. For setup or a missing topic, search that SDK’s README for the relevant section, then its official docs if needed.
