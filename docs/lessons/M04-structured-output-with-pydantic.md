# M04 — Structured output: JSON triage validated with Pydantic

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M03.

### Before implementation

**Concepts**
- Three layers of structured output: a format instruction in the prompt, parsing, and validation.
- Why valid JSON can still be wrong (an unknown category, a missing field), and why server-side validation stays mandatory.
- Bounded repair: at most one retry with the validation error, then a controlled `InvalidOutput`, never a loop.

**Python**
- **Pydantic `BaseModel`:** typed fields, `Literal[...]` for closed sets, `Field(max_length=...)`.
- **`model_validate_json` / `ValidationError`:** parse and validate in one step; read `.errors()`.
- **Extracting JSON from model text:** `json.loads`, plus stripping code fences with `str.strip` or a small regex.
- **Type hints** on function signatures (`def triage(text: str, llm: LLMPort) -> Triage`).

### During implementation

- Install Pydantic into the venv and pin it in `requirements.txt`.
- Test the parser with hand-written broken outputs before trying the model.

## Implementation task

Define `Triage` (category from a closed list, severity low/medium/high/critical, summary, missing_information) and implement `triage(text, llm)`: render the template, call the model, parse and validate, allow at most one repair attempt, then raise `InvalidOutput`. Make `MockLLM` able to return scripted text for tests. **Requires approval to install pydantic.**

## Acceptance criteria

- [ ] Unit tests cover: valid JSON, JSON inside a code fence, an unknown category, a missing field, and non-JSON text.
- [ ] No input causes more than two model calls.
- [ ] The 12 tickets from M03 run end-to-end on the local model; the valid-output rate is recorded in your notes.
- [ ] `python -m pytest` passes offline.

## Learning resources

- [Pydantic — models](https://docs.pydantic.dev/latest/concepts/models/)
- [Pydantic — validation errors](https://docs.pydantic.dev/latest/errors/validation_errors/)
- [typing.Literal](https://docs.python.org/3/library/typing.html#typing.Literal)
- [re](https://docs.python.org/3/library/re.html)
- [IBM course 1, *Develop Generative AI Applications: Get Started* — Module 3: Build a Generative AI Application with LangChain (complementary, at your own pace)](https://www.coursera.org/learn/develop-generative-ai-applications-get-started)
- [IBM course 10, *RAG and Agentic AI Capstone Project* — Module 1: Build a Structured Generative AI Application (complementary, at your own pace)](https://www.coursera.org/learn/rag-and-agentic-ai-capstone-project)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
