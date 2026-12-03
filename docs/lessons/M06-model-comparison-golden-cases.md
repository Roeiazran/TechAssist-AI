# M06 — Choosing a model: golden cases, latency and token cost

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M05.

### Before implementation

**Concepts**
- Benchmarks are not your data: compare models on your own golden cases.
- Criteria: valid-output rate, accuracy, latency p50/p95, tokens per request, licence, memory.
- Documenting a decision so someone can reproduce it later (date, model version, settings).

**Python**
- **`time.perf_counter()`** for latency; **`statistics.median` / `quantiles`** for p50/p95.
- **JSON Lines** (`.jsonl`): one record per line, appended safely; read back with a loop.
- **`csv.DictWriter`** to export a comparison table.

### During implementation

- Run each model on exactly the same cases and settings.
- Never type a number into a table that you did not measure.

## Implementation task

Write a small script that runs the golden tickets against two or three local models, records validity, correctness, latency and token counts to JSONL, and prints a comparison table. Choose a default model and record the decision.

## Acceptance criteria

- [ ] Every number in the table comes from the JSONL results file.
- [ ] p50 and p95 latency are reported per model.
- [ ] The chosen model, the reasons and the date are in your notes.
- [ ] The script runs only when asked (it is not part of the offline test suite).

## Learning resources

- [time.perf_counter](https://docs.python.org/3/library/time.html#time.perf_counter)
- [statistics](https://docs.python.org/3/library/statistics.html)
- [csv](https://docs.python.org/3/library/csv.html)
- [Hugging Face — model cards](https://huggingface.co/docs/hub/models-cards)
- [IBM course 1, *Develop Generative AI Applications: Get Started* — Module 3: Build a Generative AI Application with LangChain (complementary, at your own pace)](https://www.coursera.org/learn/develop-generative-ai-applications-get-started)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
