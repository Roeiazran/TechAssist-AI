# M07 — A command-line interface for triage

**Status:** Not started  **Estimated duration:** 1 day (~2–3 h)

## Learning topics

**Prerequisite:** M06.

### Before implementation

**Concepts**
- The interface is an adapter too: the CLI only parses input, calls the use case and prints the result.
- Standard output versus standard error, and exit codes for scripts and CI.
- Input limits at the boundary (maximum length) before any model call.

**Python**
- **`argparse`:** subcommands, required and optional arguments, `--help` for free.
- **`sys.stdin`, `sys.stdout`, `sys.stderr`** and **`sys.exit(code)`**.
- **`if __name__ == "__main__":`** and running a module with `python -m techassist.cli`.

### During implementation

- Print JSON results to stdout and errors to stderr.
- Exit with 0 on success, 2 on usage errors, 1 on provider errors.

## Implementation task

Add `python -m techassist.cli triage "<text>"` (and reading from stdin with `-`). It validates input length, prints the `Triage` as JSON, and maps errors to clear messages and exit codes. (The course builds a Flask web app for the same purpose; Flask is optional here.)

## Acceptance criteria

- [ ] `--help` documents the command.
- [ ] An overly long input is rejected before any model call (exit code 2).
- [ ] With Ollama stopped: a message on stderr and exit code 1.
- [ ] CLI tests use `capsys` and a mock LLM; they run offline.

## Learning resources

- [argparse tutorial](https://docs.python.org/3/howto/argparse.html)
- [sys](https://docs.python.org/3/library/sys.html)
- [__main__](https://docs.python.org/3/library/__main__.html)
- [pytest — capturing output (capsys)](https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html)
- [Flask (course alternative)](https://flask.palletsprojects.com/)
- [IBM course 1, *Develop Generative AI Applications: Get Started* — Module 3: Build a Generative AI Application with LangChain (complementary, at your own pace)](https://www.coursera.org/learn/develop-generative-ai-applications-get-started)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
