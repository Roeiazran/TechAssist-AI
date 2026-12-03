# M25 — A bounded, manual tool-calling loop

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M24.

### Before implementation

**Concepts**
- Why call tools manually: an allowlist, validation, budget and human approval at every step.
- LCEL for the fixed parts, and a loop for the model-driven part.
- Bounds: maximum steps and tool calls, total timeout, and token budget (via M19's guard).

**Python**
- **`while` loops with explicit exit conditions**, and `for … else` for "limit reached".
- **Dispatch tables:** `TOOLS = {"search_kb": search_kb, …}`, instead of `eval` or `getattr` on user input.
- **Validating arguments with Pydantic** before calling a tool.

### During implementation

- Test a model that asks for a non-allowlisted tool, and one that never stops.

## Implementation task

Implement `diagnose(question, log=None)`: a manual loop that sends tool results back to the model until a final answer, enforcing an allowlist, argument validation, `MAX_STEPS`, and the usage guard.

## Acceptance criteria

- [ ] A non-allowlisted tool is refused and the loop continues safely.
- [ ] The loop stops at `MAX_STEPS` with a clear result (test with a scripted mock).
- [ ] Every tool result is sent back with its call id.
- [ ] Each step is counted by the usage guard.

## Learning resources

- [for … else (tutorial)](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements-and-else-clauses-on-loops)
- [LangChain — messages](https://docs.langchain.com/oss/python/langchain/messages)
- [IBM course 6, *Fundamentals of Building AI Agents* — Module 2: LCEL and Manual Tool Calling in LangChain (complementary, at your own pace)](https://www.coursera.org/learn/fundamentals-of-building-ai-agents)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
