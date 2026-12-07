# M00 — Contracts, mock adapters and run-mode selection

**Status:** Completed  **Estimated duration:** 1 day (~3 h)

## Learning topics

**Prerequisite:** working knowledge of Python (functions, classes, imports).

### Before implementation

**Concepts**
- TechAssist AI is a *client* of existing models: it builds context, validates output and limits cost; it does not train models.
- Layers: interfaces → use cases → domain rules → **ports** → **adapters**. Use cases depend only on ports.
- Ports and adapters (dependency inversion): a port is a contract ("generate text", "embed texts"); an adapter implements it (mock now, Ollama or watsonx later).
- Contract check: every adapter must pass the same checks as the mock.
- Run modes: `mock`, `demo` (labelled SIMULATED), `local`, `ibm_cloud`, and a reserved future slot. Only `mock` exists in this milestone.
- Fail closed: an unavailable mode or provider raises a clear error and never silently falls back.
- Denial of Wallet, as background only: why quotas and fail-closed behaviour matter (controls come in M19).

**Python**
- **Packages and modules:** a folder with `__init__.py` is importable. Running `python3` from the project root puts the current folder on `sys.path`.
- **Custom exceptions:** `class ProviderError(Exception)` and its subclasses. Callers catch the base type or a specific one. Messages never contain secrets.
- **`@dataclass(frozen=True)`:** immutable value objects with fields, type hints, defaults and automatic `__eq__`.
- **`typing.Protocol`:** structural typing; `@runtime_checkable` allows `isinstance` (it checks method names only).
- **`enum.Enum`:** a closed set of run modes; `RunMode("prod")` raises `ValueError`.
- **`os.environ.get(name, default)`:** read configuration with a safe default.
- **`hashlib.sha256` over `hash()`:** `hash()` of a string changes between processes (`PYTHONHASHSEED`), so it isn't reproducible.

### During implementation

- `assert` for simple checks, and its limit: asserts are removed with `python3 -O`.
- An uncaught exception exits with a nonzero code (`echo $?`).
- `__pycache__/` holds compiled bytecode; it's regenerated and git-ignored.

## Implementation task

Create the `techassist` package: a small error hierarchy; `LLMPort` with `GenerationRequest`/`GenerationResult`; `EmbeddingPort`; a deterministic `MockLLM` (output labelled `[SIMULATED]`) and `MockEmbeddings` (hash-based vectors); and a `config` function that reads `TECHASSIST_MODE`, returns the mocks for `mock`, and raises a clear "not implemented yet" error for every other mode. Add `check_m0.py` that verifies the contract with `assert`. Standard library only: no installs, network or keys.

## Acceptance criteria

- [x] `python3 -c "import techassist, techassist.ports, techassist.adapters.mock; print('ok')"` prints `ok`.
- [x] `QuotaExceeded` and `ProviderUnavailable` are subclasses of `ProviderError`.
- [x] `MockLLM` returns a `GenerationResult` whose text starts with `[SIMULATED]` and has `simulated=True`.
- [x] The same request gives an equal result twice; the same text gives the same vector even across separate `python3` runs.
- [x] `TECHASSIST_MODE` unset → mocks; `ibm_cloud`, `demo` or `local` → a clear error, never a mock answer.
- [x] `python3 check_m0.py` exits with code 0, with no network and no keys.
- [x] Only the mode-selection function imports adapters; everything else imports from `techassist.ports`.

## Learning resources

- [Python tutorial — Packages](https://docs.python.org/3/tutorial/modules.html#packages)
- [Python tutorial — User-defined exceptions](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions)
- [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol)
- [enum](https://docs.python.org/3/library/enum.html)
- [os.environ](https://docs.python.org/3/library/os.html#os.environ)
- [hashlib](https://docs.python.org/3/library/hashlib.html)
- [The assert statement](https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Personal notes

**Topics studied:**
Packages and modules; custom exception hierarchies; `@dataclass(frozen=True)`; `typing.Protocol` and `@runtime_checkable`; `enum.Enum`; `os.environ.get`; `hashlib.sha256` vs `hash()`; `assert`, `try/except/else/finally` and process exit codes; docstrings (PEP 257) and PEP 8 style.

**Areas for practical reinforcement:**
Exception control flow; structural typing; Enum conversion; deterministic hashing; module loading.
