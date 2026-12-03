# M31 — Workflow design patterns in LangGraph

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M29.

### Before implementation

**Concepts**
- Agentic frameworks: what they give and cost.
- Patterns: prompt chaining, routing, parallelisation, orchestrator-workers, evaluator-optimizer.
- Workflow versus agent: start with a workflow and add autonomy only where it is measured to help.

**Python**
- **Parallel branches** (fan-out and fan-in) and merging partial results.
- **Structured plans** (a Pydantic list of subtasks with a maximum length).

### During implementation

- Use a multi-topic question ("VPN broken and printer missing") as the test case.

## Implementation task

Implement an orchestrator-workers branch for multi-topic questions (a planner with at most three subtasks, workers in parallel, a synthesizer with citations) and an evaluator check that every subtask is covered. Compare cost and quality with the single-path graph.

## Acceptance criteria

- [ ] The plan length is capped (test).
- [ ] Each subtask section has a valid citation, or an abstention.
- [ ] Extra model calls and tokens are measured.
- [ ] A decision on whether it's worth it is noted.

## Learning resources

- [LangGraph — workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)
- [IBM course 8, *Agentic AI with LangGraph, CrewAI, AutoGen and BeeAI* — Module 1: Agentic Frameworks and LangGraph Design Patterns for Effective AI Systems (complementary, at your own pace)](https://www.coursera.org/learn/agentic-ai-with-langgraph-crewai-autogen-and-beeai)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
