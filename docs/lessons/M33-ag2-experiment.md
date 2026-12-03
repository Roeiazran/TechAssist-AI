# M33 — AG2 (AutoGen) experiment: conversation-driven agents

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M32.

### Before implementation

**Concepts**
- AG2 concepts: ConversableAgent, two-agent and group chats, termination conditions.
- Human input modes as oversight; disabling code execution by default.
- Domain guardrails for sensitive use cases (the course's healthcare lab).

**Python**
- **Configuring third-party agents safely:** `max_turns`, no code execution, explicit tool executors.
- **Comparing APIs**: keep the task and inputs identical.

### During implementation

- Run the same five questions.

## Implementation task

In `experiments/ag2/`, build a two-agent conversation with `search_kb` registered as a tool, `max_turns` set and code execution disabled. Compare with LangGraph and CrewAI. **Requires approval to install ag2.**

## Acceptance criteria

- [ ] The conversation always terminates (`max_turns`).
- [ ] Code execution is disabled.
- [ ] The comparison is added to your notes.
- [ ] Core independence is preserved.

## Learning resources

- [AG2 documentation](https://docs.ag2.ai/latest/)
- [AG2 — ConversableAgent](https://docs.ag2.ai/latest/docs/user-guide/basic-concepts/conversable-agent/)
- [IBM course 8, *Agentic AI with LangGraph, CrewAI, AutoGen and BeeAI* — Module 3: Alternative Agentic Frameworks: BeeAI and AG2 (AutoGen) (complementary, at your own pace)](https://www.coursera.org/learn/agentic-ai-with-langgraph-crewai-autogen-and-beeai)
- [IBM course 10, *RAG and Agentic AI Capstone Project* — Module 3: Combine Agents into a Multi-Agent System (complementary, at your own pace)](https://www.coursera.org/learn/rag-and-agentic-ai-capstone-project)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
