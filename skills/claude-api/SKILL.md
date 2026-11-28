---
name: claude-api
description: |-
  Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, token counting, model migration.
  TRIGGER — read BEFORE opening the target file; don't skip because it "looks like a one-liner" — whenever: the prompt names Claude/Anthropic in any form (Claude, Anthropic, Fable, Opus, Sonnet, Haiku, `anthropic`, `@anthropic-ai`, `claude-*`, `us.anthropic.*`, `[1m]`); the user asks about an LLM (pricing/model choice/limits/caching) — never answer from memory; OR the task is LLM-shaped with provider unstated (agent/MCP/tool-definition/multi-agent/RAG/LLM-judge/computer-use; generate/summarize/extract/classify/rewrite/converse over NL; debugging refusals/cutoffs/streaming/tool-calls/tokens).
  SKIP only when another provider is being worked on (overrides all triggers): OpenAI/GPT/Gemini/Llama/Mistral/Cohere/Ollama named in the query; OR `grep -rE 'openai|langchain_openai|google.generativeai|genai|mistralai|cohere|ollama'` over the project hits (run this grep FIRST if no provider named — don't Read the file).
license: Complete terms in LICENSE.txt
---
# Claude API
**Before anything:** any detail not below (model specifics, thinking table, caching, fast mode, task budgets, Bedrock/Vertex/Foundry clients, context editing, server tools, files, citations, batches, admin, WIF, full pitfalls) → read `shared/quick-reference.md`. Never answer API questions from memory; the `{lang}/` files override training priors.

## Rules
- Non-Anthropic markers in the target (`openai`, `langchain_openai`, `gpt-*`, provider-neutral request) → stop and ask; never inject Anthropic calls into that file.
- Code uses the official SDK for the language; raw HTTP only if asked, a shell project, or no SDK. Never mix, never OpenAI-compatible shims.
- Never guess SDK names/signatures: use `{lang}/claude-api/*.md`. Fetch/clone fails → write from those tables, don't retry.

## Defaults
- Model `claude-opus-5-5` unless the user names another. Adaptive thinking `thinking: {type: "adaptive"}`.
- Stream long input/output (`.get_final_message()` / `.finalMessage()`); streaming client tools get `eager_input_streaming: true`.
- `max_tokens`: ~16000 non-streaming, ~64000 streaming, ~256 classification.
- Effort: `output_config: {effort: low|medium|high|xhigh|max}` (Opus 5.5 default `medium`; set explicitly).
- Structured output: `output_config.format` / `client.messages.parse()`; strict tools: `strict: true` on the tool.

## Current API (stale priors)
- Opus 5.5 / Sonnet 5.5 / Fable 5.1: thinking can't be disabled (`disabled`, `budget_tokens` → 400; Sonnet 5.5 uses `{type: "between_tools"}`); forced `tool_choice` `any`/`tool` → 400 (use `auto` + instruction + `strict`).
- Prefill → 400 on all 4.6+ models.
- Web tools `web_search_20260209`, `web_fetch_20260209`; code execution `code_execution_20260521` → `bash_code_execution_tool_result`.
- Files/Skills GA: `client.files.*`, `client.skills.*`, no beta header.
- PHP named args camelCase (`maxTokens`).
- Third-party platforms: dedicated client (`AnthropicBedrockMantle`, `AnthropicFoundry`, Vertex), not `base_url`.

## Models (cached; live: Models API)
| Model | ID | $/1M in/out |
|---|---|---|
| Fable 5.1 | `claude-fable-5-1` | 10/50 |
| Opus 5.5 (default) | `claude-opus-5-5` | 4/20 |
| Sonnet 5.5 | `claude-sonnet-5-5` | 2/10 |
| Haiku 5.5 | `claude-haiku-5-5` | 0.10/0.50 |
All 1M context, 128K output. Older/other IDs and per-model quirks: quick-reference.

## Auth
Unset `ANTHROPIC_API_KEY` ≠ no credentials. Run `ant auth status`; SDK/`ant` pick up profiles. Raw curl: `ant auth print-credentials --access-token` + `anthropic-beta: oauth-2025-04-20`. Only then suggest `ant auth login`. Details: `shared/anthropic-cli.md`.

## Language
Detect from project files → `python/`, `typescript/` (also JS), `java/` (Kotlin, Scala), `go/`, `ruby/`, `csharp/`, `php/`, `curl/`. Ambiguous → ask; unknown → Python; unsupported → `curl/`. Always read `{lang}/claude-api/README.md` first.

## Surface
Simplest tier that works: single call → workflow (API + tools) → agent. Agent only if multi-step, worth the cost, viable, recoverable.
- Own loop / Tool Runner (`client.beta.messages.tool_runner`): Claude API + tools.
- Anthropic-hosted loop + sandbox, schedules, outcomes, multi-agent: Managed Agents (`shared/managed-agents-overview.md`, then the topical `shared/managed-agents-*.md`).
- Claude Agent SDK is a separate product; this skill doesn't generate it.

## Subcommands → read immediately and follow
| Command | File |
|---|---|
| `migrate` | `shared/model-migration.md` (confirm scope first) |
| `prompt-audit` | `shared/prompt-audit.md` |
| `upgrade` | `{lang}/claude-api/sdk-upgrade.md` |
| `cost-optimize` | `shared/cost-optimization.md` |
| `build-eval` | `shared/evals/build-eval.md` |
| `hillclimb` | `shared/evals/eval-hillclimb.md` |
| `preserved-thinking-migration` | `shared/preserved-thinking-migration.md` |
| `managed-agents-onboard [quickstart\|url]` | `shared/managed-agents-onboarding*.md`, `shared/managed-agents-quickstarts/` |

## Task → files
- Streaming/chat: `{lang}/claude-api/streaming.md`
- Tools/agents: `shared/tool-use-concepts.md`, `{lang}/claude-api/tool-use.md`, `shared/agent-design.md`
- Batches: `{lang}/claude-api/batches.md` · Files: `{lang}/claude-api/files-api.md`
- Caching: `shared/prompt-caching.md` (verify `usage.cache_read_input_tokens`)
- Token counts: `shared/token-counting.md` (`messages.count_tokens`, never tiktoken)
- Errors: `shared/error-codes.md` · Admin: `shared/admin-api.md` · Eval check: `shared/evals/eval-audit.md`
- Latest docs: URLs in `shared/live-sources.md`
