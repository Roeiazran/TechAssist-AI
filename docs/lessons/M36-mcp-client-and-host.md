# M36 — MCP client and host: using the server from the graph

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M35.

### Before implementation

**Concepts**
- Client lifecycle: connect, initialize (capabilities), list, call, close.
- A host with several servers: tool namespacing, an allowlist per server, detecting tool-list changes.
- Performance: reuse connections, cache tool lists, set timeouts.

**Python**
- **`async with`** for client sessions; **`asyncio.wait_for`** for timeouts.
- **Bridging async and sync code** (`asyncio.run` at the edge).
- **Hashing a tool list** (`json.dumps(sort_keys=True)` + sha256) to detect changes.

### During implementation

- Test the server with an in-memory client before connecting the graph.

## Implementation task

Write in-memory client tests for the server, then make the LangGraph graph call `search_kb` through an MCP client (stdio) with an allowlist and timeouts; detect and refuse changed tool lists.

## Acceptance criteria

- [ ] In-memory tests cover listing, calling and bad input.
- [ ] The graph answers gold-set questions via MCP with the same results as the direct call.
- [ ] A tool not on the allowlist never reaches the model.
- [ ] A changed tool list is detected (test).

## Learning resources

- [FastMCP — client](https://gofastmcp.com/clients/client)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [LangChain — MCP](https://docs.langchain.com/oss/python/langchain/mcp/index)
- [asyncio — tasks and timeouts](https://docs.python.org/3/library/asyncio-task.html)
- [IBM course 9, *Build AI Agents using MCP* — Module 3: MCP Hosts and Clients (complementary, at your own pace)](https://www.coursera.org/learn/build-ai-agents-using-mcp)
- [IBM course 10, *RAG and Agentic AI Capstone Project* — Module 4: Integrate Agents, RAG, and Tools with MCP (complementary, at your own pace)](https://www.coursera.org/learn/rag-and-agentic-ai-capstone-project)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
