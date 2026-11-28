---
name: mcp-builder
description: Use when building an MCP server (TypeScript or Python) that exposes an external API or service as tools for LLMs.
license: Complete terms in LICENSE.txt
---
# MCP Server Builder

**1. Research**
- Read the spec: start at `https://modelcontextprotocol.io/sitemap.xml`, then fetch pages with a `.md` suffix.
- Read the target API's auth, endpoints and data models.
- Read `reference/mcp_best_practices.md`.
- **Stack:** TypeScript by default. Use Streamable HTTP with stateless JSON for remote servers and stdio for local ones.
- **TS SDK v2** (`@modelcontextprotocol/server`) for new servers: fetch `https://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/main/README.md` and read `reference/node_mcp_server_v2.md`.
- **TS SDK v1** (`@modelcontextprotocol/sdk`) only if the project already uses it: read `reference/node_mcp_server.md`, and tell the user once that v1 gets fixes only. Never mix v1 and v2.
- **Python:** fetch `https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/main/README.md` and read `reference/python_mcp_server.md`.

**2. Implement**
- Build shared pieces first: an auth'd API client, error helpers, JSON or Markdown formatting, pagination.
- Cover the common endpoints broadly, plus a few workflow tools.
- Name tools with a prefix and a verb (`github_create_issue`).
- Validate inputs with Zod or Pydantic, with constraints and examples. Set an `outputSchema` and return `structuredContent`.
- Keep descriptions concise. Return focused, paginated data. Make errors actionable (say what to try next).
- Set the `readOnlyHint`, `destructiveHint`, `idempotentHint` and `openWorldHint` annotations.

**3. Test**
- TS: `npm run build`. For v2, also run the self-check in the v2 guide.
- Python: `python -m py_compile`.
- Check either with `npx @modelcontextprotocol/inspector`.

**4. Evaluate** (follow `reference/evaluation.md`)
- Write 10 questions, each independent, read-only, needing several tool calls, realistic, with one stable answer you can string-match.
- Solve each one yourself to confirm the answer.
- Format: `<evaluation><qa_pair><question>…</question><answer>…</answer></qa_pair></evaluation>`.
