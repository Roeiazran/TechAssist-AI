# M32 — CrewAI experiment: agents, tasks and crews

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M31.

### Before implementation

**Concepts**
- CrewAI concepts: Agent (role, goal, backstory, tools), Task (expected output), Crew (process: sequential or hierarchical).
- Structured outputs with Pydantic; YAML configuration.
- Tools on agents versus tools on tasks (least privilege).
- Hidden internal calls make cost harder to see.

**Python**
- **Separate experiment environment or extras** so CrewAI's dependencies don't touch the core.
- **YAML basics** for agent and task definitions.

### During implementation

- Use the same five questions and the same local model as earlier comparisons.

## Implementation task

In `experiments/crewai/`, build a two-agent crew (triager and KB answerer) using your `search_kb` tool, run the five questions, and compare answers, model calls and code size with your LangGraph version. **Requires approval to install crewai.**

## Acceptance criteria

- [ ] The crew runs on the five questions.
- [ ] Tools are attached at the narrowest level.
- [ ] A comparison is noted.
- [ ] The core package doesn't import CrewAI.

## Learning resources

- [CrewAI — agents](https://docs.crewai.com/en/concepts/agents)
- [CrewAI — tasks](https://docs.crewai.com/en/concepts/tasks)
- [CrewAI — crews](https://docs.crewai.com/en/concepts/crews)
- [CrewAI — tools](https://docs.crewai.com/en/concepts/tools)
- [IBM course 8, *Agentic AI with LangGraph, CrewAI, AutoGen and BeeAI* — Module 2: CrewAI Fundamentals and Advanced Applications (complementary, at your own pace)](https://www.coursera.org/learn/agentic-ai-with-langgraph-crewai-autogen-and-beeai)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
