# M37 — MCP security: approval, elicitation, sampling and roots

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M36.

### Before implementation

**Concepts**
- Sampling: the server asks the host to run the LLM, which is a cost (DoW) and injection risk. Disable it or cap it.
- Roots: client-declared boundaries; useful, but only meaningful with trusted servers.
- Elicitation and host permissions: asking the user before sensitive actions.
- Tool poisoning and "rug pulls" (changed tools after approval).

**Python**
- **Callback hooks** for approval prompts in a CLI or UI.
- **Defensive defaults:** features off unless explicitly enabled by configuration.

### During implementation

- Reuse the M30 approval service: MCP approval never replaces server-side enforcement.

## Implementation task

Expose `propose_ticket` through the MCP server, require user approval in the host before it runs (elicitation or permission prompt), keep sampling disabled by default, and document roots usage.

## Acceptance criteria

- [ ] A declined approval returns `user_declined` to the model and no proposal is created.
- [ ] An approved call still goes through M30's service rules.
- [ ] Sampling requests are refused by default (test).
- [ ] A threat-model note (five risks and controls) is in your notes.

## Learning resources

- [MCP — sampling](https://modelcontextprotocol.io/specification/2026-07-28/client/sampling)
- [MCP — roots](https://modelcontextprotocol.io/specification/2026-07-28/client/roots)
- [MCP — elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
- [MCP — authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [IBM course 9, *Build AI Agents using MCP* — Module 3: MCP Hosts and Clients (complementary, at your own pace)](https://www.coursera.org/learn/build-ai-agents-using-mcp)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
