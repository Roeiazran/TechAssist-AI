# M03 — Prompt engineering: templates, few-shot and chain-of-thought

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M02.

### Before implementation

**Concepts**
- Zero-shot, few-shot (in-context learning) and chain-of-thought prompting, and when each helps or hurts.
- Anatomy of a good instruction: role, task, constraints, output format, and what to do when unsure.
- Separating instructions from data (delimiters such as `<ticket>…</ticket>`): a first defence against prompt injection.
- Prompts are versioned artefacts: change one thing at a time and compare on the same cases.

**Python**
- **Templates in files:** load from `prompts/*.txt` with `pathlib.Path.read_text(encoding="utf-8")`.
- **`str.format` / `string.Template`:** named placeholders, and escaping braces when the prompt itself contains JSON.
- **`textwrap.dedent`** for readable multi-line strings in code.
- **Small pure functions** (`render_triage_prompt(ticket) -> str`), which are easy to unit-test.

### During implementation

- Keep `temperature` low for classification tasks.
- Record prompt version, model and temperature with every experiment.

## Implementation task

Create a triage prompt template (category, severity, one-line summary) in three versions: zero-shot, few-shot, and few-shot with an "if unsure, say what is missing" rule. Write 12 synthetic tickets with expected answers, and compare the three versions on the local model. Save results to a small table.

## Acceptance criteria

- [ ] Templates live in files and are rendered by a tested function (unit test, no model).
- [ ] Ticket text is wrapped in delimiters and the template says it is data, not instructions.
- [ ] A results table compares the three versions on the same 12 tickets (live run, local model).
- [ ] At least three failures are described in your notes with a likely cause.

## Learning resources

- [pathlib](https://docs.python.org/3/library/pathlib.html)
- [string — format string syntax and Template](https://docs.python.org/3/library/string.html)
- [textwrap](https://docs.python.org/3/library/textwrap.html)
- [IBM course 1, *Develop Generative AI Applications: Get Started* — Module 1: Foundations of Generative AI and Prompt Engineering (complementary, at your own pace)](https://www.coursera.org/learn/develop-generative-ai-applications-get-started)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
