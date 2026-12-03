# M24 — Tools and tool calling

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M18.

### Before implementation

**Concepts**
- AI agents versus LLM workflows: reasoning, tools, memory; when not to use an agent.
- Tool calling: the model *proposes* a call with arguments; your code validates and executes.
- Good tools: a precise name and description, narrow schemas, read-only by default, structured errors.
- Tool output is untrusted input.

**Python**
- **Decorators:** what `@tool` does to a function (wrapping, metadata).
- **Docstrings and type hints as schemas**: how frameworks build a tool's description from them.
- **Regex for log parsing:** error codes, timestamps, named groups.

### During implementation

- Write `analyze_log` as a plain deterministic function first, and test it without any model.

## Implementation task

Create two read-only tools: `search_kb(query, k)` (wrapping your retrieval, k capped server-side) and `analyze_log(text)` (deterministic extraction of error codes and timestamps). Bind them to the local chat model and print the tool calls it proposes for five questions.

## Acceptance criteria

- [ ] `analyze_log` is unit-tested on sample logs.
- [ ] The `k` cap and input validation are enforced inside the tools.
- [ ] Proposed tool calls for five questions are recorded, including any wrong ones.
- [ ] Tools return structured errors, never stack traces.

## Learning resources

- [Decorators — glossary](https://docs.python.org/3/glossary.html#term-decorator)
- [re — named groups](https://docs.python.org/3/library/re.html#regular-expression-syntax)
- [LangChain — tools](https://docs.langchain.com/oss/python/langchain/tools)
- [IBM course 6, *Fundamentals of Building AI Agents* — Module 1: Foundations of Tool Calling and Chaining (complementary, at your own pace)](https://www.coursera.org/learn/fundamentals-of-building-ai-agents)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
