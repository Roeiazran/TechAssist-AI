# M35 — MCP fundamentals and a FastMCP server

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M26.

### Before implementation

**Concepts**
- The problem MCP solves: N applications × M tools.
- Architecture: host, client, server; the server primitives are tools, resources and prompts.
- MCP versus REST API versus model tool calling: MCP standardises where tools come from.
- Transports: stdio (local) and Streamable HTTP (remote, needs auth); SSE is deprecated.
- Server-side limits: never trust the client.

**Python**
- **Decorator-based registration** (`@mcp.tool`, `@mcp.resource`, `@mcp.prompt`).
- **`async` / `await` basics:** coroutines, `asyncio.run`, and why MCP clients are async.
- **URI templates** for resources (`kb://documents/{doc_id}`).

### During implementation

- Run existing example servers first (as in the course lab), then your own.

## Implementation task

Create `techassist_mcp` with FastMCP: a `search_kb` tool (k capped server-side), a `kb://documents/{doc_id}` resource and a `triage` prompt, served over stdio. **Requires approval to install fastmcp.**

## Acceptance criteria

- [ ] The server starts over stdio and lists exactly one tool, one resource template and one prompt.
- [ ] `k` above the cap is clamped (test).
- [ ] Invalid input returns a structured error.
- [ ] No HTTP transport is exposed.

## Learning resources

- [MCP — architecture](https://modelcontextprotocol.io/docs/learn/architecture)
- [MCP specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP — tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP — transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [FastMCP](https://gofastmcp.com/)
- [FastMCP — server](https://gofastmcp.com/servers/server)
- [asyncio](https://docs.python.org/3/library/asyncio.html)
- [IBM course 9, *Build AI Agents using MCP* — Module 1: Getting Started with MCP (complementary, at your own pace)](https://www.coursera.org/learn/build-ai-agents-using-mcp)
- [IBM course 9, *Build AI Agents using MCP* — Module 2: MCP Server (complementary, at your own pace)](https://www.coursera.org/learn/build-ai-agents-using-mcp)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
