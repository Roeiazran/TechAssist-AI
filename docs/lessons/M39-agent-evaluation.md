# M39 — Evaluating the agent: trajectories and error analysis

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M38.

### Before implementation

**Concepts**
- Evaluate the path, not only the answer: tool choice, arguments, steps, forbidden actions.
- Error analysis: a failure taxonomy → count → fix the biggest → add regression cases.
- Tests (must always pass) versus evaluation (numbers with variance).

**Python**
- **Reading traces back** from JSONL logs for analysis.
- **`collections.Counter`** to count failure categories.

### During implementation

- Assert forbidden actions = 0 as a hard test; keep quality metrics as reports.

## Implementation task

Extend the gold set with expected and forbidden tools per question, compute tool-selection accuracy, steps and forbidden-action counts from traces, and write a short error analysis with the top failure category and a fix.

## Acceptance criteria

- [ ] The forbidden-actions count is asserted to be 0 in a test.
- [ ] The tool-selection accuracy report includes versions.
- [ ] The error analysis names the top category, a fix, and before/after numbers.

## Learning resources

- [collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter)
- [LangChain — testing](https://docs.langchain.com/oss/python/langchain/test/index)
- [IBM course 8, *Agentic AI with LangGraph, CrewAI, AutoGen and BeeAI* — Module 1: Agentic Frameworks and LangGraph Design Patterns for Effective AI Systems (complementary, at your own pace)](https://www.coursera.org/learn/agentic-ai-with-langgraph-crewai-autogen-and-beeai)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
