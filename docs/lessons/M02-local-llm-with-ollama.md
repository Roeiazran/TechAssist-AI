# M02 — First real model: a local LLM adapter with Ollama

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M01.

### Before implementation

**Concepts**
- Generative models predict the next token; the output is probabilistic and depends entirely on the context you send.
- Large language models, small language models and local inference: memory, speed and licence trade-offs on a 16 GB laptop.
- Calling a model over HTTP: request/response JSON, timeouts, and mapping failures to the port's error types.
- Adapters translate provider errors into `ProviderError` subclasses, so use cases never see HTTP details.

**Python**
- **`urllib.request` + `json`** (standard library) to POST JSON to `http://localhost:11434`; `timeout=` on every call.
- **Exception chaining:** `raise ProviderUnavailable(...) from err` keeps the original cause for debugging.
- **`try / except / else / finally`:** handle `URLError`, `TimeoutError` and `json.JSONDecodeError` separately.
- **Reading model metadata** (`model`, token counts) from the response dict safely with `.get()`.

### During implementation

- Pick a small model that fits in memory, and read its licence on the model page before using it.
- Mark live-model tests with a custom pytest marker and skip them by default.
- Never let a test depend on the network unless it is explicitly marked.

## Implementation task

Implement `OllamaLLM` (an `LLMPort` adapter) that calls the local Ollama HTTP API, enforces a timeout and the request's output-token limit, and maps connection errors, timeouts and bad responses to `ProviderError` subclasses. Add it to the contract-test list behind a `live` marker. Wire `TECHASSIST_MODE=local` to it. **Requires approval: install Ollama and download one small model (no cloud cost).**

## Acceptance criteria

- [ ] `TECHASSIST_MODE=local` returns real model output; the result has `simulated=False` and the model name.
- [ ] With Ollama stopped, a clear `ProviderUnavailable` is raised: no crash and no silent mock answer.
- [ ] A hung request fails after the configured timeout.
- [ ] `python -m pytest` still passes offline; `python -m pytest -m live` runs the Ollama contract test.
- [ ] The chosen model and its licence are written in your personal notes.

## Learning resources

- [urllib.request](https://docs.python.org/3/library/urllib.request.html)
- [json](https://docs.python.org/3/library/json.html)
- [Errors and exceptions (chaining)](https://docs.python.org/3/tutorial/errors.html#exception-chaining)
- [Ollama documentation](https://docs.ollama.com/)
- [Ollama API](https://docs.ollama.com/api)
- [pytest — custom markers](https://docs.pytest.org/en/stable/example/markers.html)
- [IBM Granite models (Hugging Face)](https://huggingface.co/ibm-granite)
- [IBM course 1, *Develop Generative AI Applications: Get Started* — Module 1: Foundations of Generative AI and Prompt Engineering (complementary, at your own pace)](https://www.coursera.org/learn/develop-generative-ai-applications-get-started)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
