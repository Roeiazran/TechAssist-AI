# M05 — LangChain core: chat models, prompt templates and LCEL chains

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M04.

### Before implementation

**Concepts**
- What LangChain provides (a common model interface, prompt templates, output parsers, chains) and what it costs (another abstraction layer, API churn).
- Chains versus agents: a fixed path versus a model choosing actions.
- LCEL: composing `prompt | model | parser`, and `invoke` / `batch` / `stream`.
- Keeping frameworks inside adapters so business logic does not depend on them.

**Python**
- **Operator overloading:** how `a | b` works through `__or__`; why LCEL reads left to right.
- **Generators and iteration:** what `stream()` returns and how to consume it with a `for` loop.
- **Optional dependencies:** importing LangChain only inside the adapter module.

### During implementation

- Pin `langchain-core` and the Ollama integration package; record the versions in your notes, because tutorials age quickly.
- Compare the LCEL triage chain with your M04 version on the same tickets.

## Implementation task

Re-implement the triage call as an LCEL chain (`ChatPromptTemplate | chat model | JSON parser`) inside a new adapter, keep `triage()` validating with your Pydantic model, and compare behaviour and code size with M04. Decide (and note why) which version stays as default. **Requires approval to install LangChain packages.**

## Acceptance criteria

- [ ] The LCEL adapter passes the same triage unit tests (with a fake chat model) as the M04 version.
- [ ] No module outside the adapter imports LangChain.
- [ ] A short written comparison (lines of code, error handling, readability) is in your notes.
- [ ] Package versions are pinned in `requirements.txt`.

## Learning resources

- [LangChain overview](https://docs.langchain.com/oss/python/langchain/overview)
- [LangChain — models](https://docs.langchain.com/oss/python/langchain/models)
- [LangChain — messages](https://docs.langchain.com/oss/python/langchain/messages)
- [LangChain — structured output](https://docs.langchain.com/oss/python/langchain/structured-output)
- [Python data model — emulating numeric types (`__or__`)](https://docs.python.org/3/reference/datamodel.html#emulating-numeric-types)
- [Generators (tutorial)](https://docs.python.org/3/tutorial/classes.html#generators)
- [IBM course 1, *Develop Generative AI Applications: Get Started* — Module 1: Foundations of Generative AI and Prompt Engineering (complementary, at your own pace)](https://www.coursera.org/learn/develop-generative-ai-applications-get-started)
- [IBM course 1, *Develop Generative AI Applications: Get Started* — Module 2: Introduction to LangChain in GenAI Applications (complementary, at your own pace)](https://www.coursera.org/learn/develop-generative-ai-applications-get-started)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
