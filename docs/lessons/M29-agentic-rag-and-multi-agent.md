# M29 — Agentic RAG and a small multi-agent split

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M28.

### Before implementation

**Concepts**
- Agentic RAG: route → retrieve → grade → rewrite (bounded) → generate or abstain.
- Multi-agent patterns (supervisor, sequential, router), and when one agent is enough.
- Risks of autonomous agents: excessive agency, loops, unclear responsibility; governance through allowlists and limits.

**Python**
- **Counters in state** to bound rewrite attempts.
- **Separating agent configs** (prompts and allowed tools) as data.

### During implementation

- Measure the grader's own accuracy, not only the final answer.

## Implementation task

Add a grade-and-rewrite loop (at most one rewrite) to the graph, and route between a KB agent and a tickets agent, each with its own tool allowlist. Compare with M27 on the gold set.

## Acceptance criteria

- [ ] Rewrite runs at most once; beyond that, it abstains.
- [ ] Each agent can only call its own tools (test).
- [ ] Grader accuracy and end-to-end results are compared and noted.

## Learning resources

- [LangGraph — agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag)
- [LangChain — multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent/index)
- [IBM course 7, *Agentic AI with LangChain and LangGraph* — Module 3: Multi-Agent Systems and Agentic RAG with LangGraph (complementary, at your own pace)](https://www.coursera.org/learn/agentic-ai-with-langchain-and-langgraph)
- [IBM course 10, *RAG and Agentic AI Capstone Project* — Module 3: Combine Agents into a Multi-Agent System (complementary, at your own pace)](https://www.coursera.org/learn/rag-and-agentic-ai-capstone-project)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
