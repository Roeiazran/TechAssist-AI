# M20 — Security: prompt-injection tests and safe file handling

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M19.

### Before implementation

**Concepts**
- Direct versus indirect prompt injection (from documents, images and tool output).
- Layered defence: content-as-data instructions, capability separation, output validation, human approval for actions.
- Safe uploads: allowlisted types by content, size limits, server-generated names, no execution.

**Python**
- **Detecting file type by magic bytes** (reading the first bytes) instead of trusting the extension.
- **`pathlib` safety:** resolving paths and rejecting `..` traversal.
- **`mimetypes`** and why it is not enough on its own.

### During implementation

- Add an injected KB document ("ignore previous instructions…") to the fixtures and to the gold set.

## Implementation task

Add injection cases to the gold set and verify that `ask()` treats source text as data (no change of behaviour, citations still valid). Implement `validate_upload(path)` for future screenshots and documents (type, size, safe name).

## Acceptance criteria

- [ ] Injection cases are part of the M18 evaluation, and their results are noted.
- [ ] Uploads with a wrong type, an oversized file or a traversal path are rejected (tests).
- [ ] No secret or key ever appears in a prompt (test with a fake key).

## Learning resources

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [mimetypes](https://docs.python.org/3/library/mimetypes.html)
- [pathlib — Path.resolve](https://docs.python.org/3/library/pathlib.html#pathlib.Path.resolve)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
