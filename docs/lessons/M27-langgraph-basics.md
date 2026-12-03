# M27 — LangGraph basics: state, nodes, edges and checkpoints

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M25.

### Before implementation

**Concepts**
- Generative versus agentic AI; why a graph helps with state, loops and conditions.
- LangGraph building blocks: typed state, nodes, edges, conditional edges, START/END, compile.
- Persistence with a checkpointer and `thread_id`: memory, resuming, and pausing for approval.

**Python**
- **`TypedDict`** for state, and `Annotated` with reducers (for example appending messages).
- **Functions returning partial dicts** (state updates).
- **Literal return types** for routing functions.

### During implementation

- Draw the graph before writing code.
- Keep your existing use cases; nodes call them.

## Implementation task

Build a support graph: `triage → route → retrieve → answer`, with a conditional edge (KB question or escalate), a step counter, and an in-memory checkpointer. Run it on the gold set and compare with plain `ask()`. **Requires approval to install langgraph.**

## Acceptance criteria

- [ ] The graph runs end-to-end with the local model and with a mock.
- [ ] Routing is unit-tested with mock triage results.
- [ ] Re-running with the same `thread_id` resumes from the checkpoint.
- [ ] The gold-set comparison with `ask()` is noted.

## Learning resources

- [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangGraph — Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)
- [LangGraph — persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [typing.TypedDict](https://docs.python.org/3/library/typing.html#typing.TypedDict)
- [IBM course 7, *Agentic AI with LangChain and LangGraph* — Module 1: Introduction to LangGraph (complementary, at your own pace)](https://www.coursera.org/learn/agentic-ai-with-langchain-and-langgraph)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
