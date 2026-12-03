# M28 — Self-improving agents: reflection and ReAct

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M27.

### Before implementation

**Concepts**
- Reflection (generate → critique → revise), Reflexion (critique plus evidence and memory), and ReAct (thought → action → observation).
- Rule-based critique ("is every claim cited?") is cheaper and more reliable than "is this good?".
- Self-improvement multiplies cost; keep it only if metrics improve.

**Python**
- **Loops in a graph** with an explicit maximum.
- **Structured critique objects** (Pydantic) instead of free text.

### During implementation

- Measure tokens before and after adding reflection.

## Implementation task

Add a ReAct-style answer node that can call the M24–M26 tools, and a one-round citation-reflection node (a rule-based check, then one revise). Evaluate both on the gold set.

## Acceptance criteria

- [ ] Reflection runs at most one round (test).
- [ ] The uncited-claim rate before and after is measured.
- [ ] The token increase is measured and noted.
- [ ] A decision to keep or drop reflection is recorded with numbers.

## Learning resources

- [ReAct (arXiv:2210.03629)](https://arxiv.org/abs/2210.03629)
- [Reflexion (arXiv:2303.11366)](https://arxiv.org/abs/2303.11366)
- [Self-Refine (arXiv:2303.17651)](https://arxiv.org/abs/2303.17651)
- [LangGraph — workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)
- [IBM course 7, *Agentic AI with LangChain and LangGraph* — Module 2: Build Self-Improving Agents with LangGraph (complementary, at your own pace)](https://www.coursera.org/learn/agentic-ai-with-langchain-and-langgraph)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
