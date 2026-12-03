# M38 — Request tracing and token accounting

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M30.

### Before implementation

**Concepts**
- Logs, metrics and traces; a trace as a tree of steps for one request.
- Token accounting per step, request and day, to manage the free quota.
- Redaction: no keys, PII or full prompts in logs by default.

**Python**
- **`logging`** with a JSON formatter; log levels; one logger per module.
- **`contextvars`** to carry a correlation id through a request.
- **Context managers** (`with span("retrieve"):`) to time steps.

### During implementation

- Inject a fake key and fake PII in a test and assert they never reach the log output.

## Implementation task

Add structured JSON logging with a correlation id, a timing context manager per step, token counts per model call, and a daily summary script. Redact secrets and user text by default.

## Acceptance criteria

- [ ] Every request's log lines share one correlation id.
- [ ] Fake key and PII never appear in logs (test).
- [ ] The summary script reports tokens and p95 latency per day.
- [ ] Logging works in every mode, including mock.

## Learning resources

- [logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [contextvars](https://docs.python.org/3/library/contextvars.html)
- [contextlib.contextmanager](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager)
- [LangChain — observability](https://docs.langchain.com/oss/python/langchain/observability)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
