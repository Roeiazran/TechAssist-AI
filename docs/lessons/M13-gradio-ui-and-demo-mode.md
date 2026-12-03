# M13 — A Gradio UI and a labelled demo mode

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M12.

### Before implementation

**Concepts**
- The UI is an adapter: it calls `ask()` and shows the answer, citations and the run mode.
- Demo mode: prepared answers for fixed scenarios, always labelled "SIMULATED — not live AI".
- A live failure shows a fail-closed message, never a demo answer in disguise.

**Python**
- **Callbacks:** passing a function to Gradio; inputs and outputs map to arguments and return values.
- **Closures / `functools.partial`** to give the callback its dependencies.
- **Formatting output** (Markdown strings with citation lists).

### During implementation

- Run locally only; public hosting is decided much later (M41).

## Implementation task

Build a local Gradio app: a question box → `ask()` → answer, citations and a visible mode label. Implement a `DemoLLM` adapter for `TECHASSIST_MODE=demo` with a few scripted scenarios. **Requires approval to install gradio.**

## Acceptance criteria

- [ ] The app runs with `python -m techassist.ui` in demo mode, without any model.
- [ ] Every demo answer shows the SIMULATED label.
- [ ] In local mode with Ollama stopped, the UI shows a clear error, not a demo answer.
- [ ] The UI module contains no retrieval or prompt logic.

## Learning resources

- [Gradio — quickstart](https://www.gradio.app/guides/quickstart)
- [Gradio — docs](https://www.gradio.app/docs)
- [functools.partial](https://docs.python.org/3/library/functools.html#functools.partial)
- [IBM course 2, *Build RAG Applications: Get Started* — Module 2: Build Apps with RAG (complementary, at your own pace)](https://www.coursera.org/learn/build-rag-applications-get-started)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
