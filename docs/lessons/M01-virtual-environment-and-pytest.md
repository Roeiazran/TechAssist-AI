# M01 — Virtual environment, dependencies and unit tests with pytest

**Status:** Not started  **Estimated duration:** 1 day (~3 h)

## Learning topics

**Prerequisite:** M00.

### Before implementation

**Concepts**
- Why isolate dependencies per project; reproducibility with pinned versions.
- Unit tests versus ad-hoc checks: automatic discovery, clear failure reports, one command to run everything.
- Testing a contract once and reusing it for every adapter (parametrised tests).

**Python**
- **`python3 -m venv .venv`** creates an isolated interpreter and site-packages; `source .venv/bin/activate` / `deactivate`.
- **`pip install`, `pip freeze`, `requirements.txt`** (pin exact versions with `==`).
- **pytest basics:** test discovery (`test_*.py`, `test_*` functions), plain `assert` with rich diffs, `pytest.raises`.
- **Fixtures** (`@pytest.fixture`) for shared setup; **`@pytest.mark.parametrize`** to run one test over many inputs.
- **`monkeypatch.setenv` / `delenv`** to test configuration without touching your real shell environment.

### During implementation

- Run tests with `python -m pytest` from the project root so `techassist` is importable.
- Read a failing assertion report; make a test fail on purpose once to see it.
- Add `.venv/` to `.gitignore` (it is machine-specific and rebuilt from `requirements.txt`).

## Implementation task

Create a virtual environment, install `pytest`, and record it in `requirements.txt`. Convert `check_m0.py` into `tests/test_contracts.py` and `tests/test_config.py`: a parametrised contract test over a list of LLM adapters (only `MockLLM` for now), embedding determinism, and configuration behaviour using `monkeypatch`. **Requires approval to install pytest.**

## Acceptance criteria

- [ ] `.venv/` exists and is git-ignored; `requirements.txt` lists pinned versions.
- [ ] `python -m pytest` passes with no network and no keys.
- [ ] The contract test is parametrised over an adapter list, so adding an adapter later means adding one entry.
- [ ] Config tests cover default `mock`, an unknown mode, and an unimplemented mode, all via `monkeypatch`.
- [ ] Breaking `MockLLM` on purpose makes a test fail with a readable message.

## Learning resources

- [venv](https://docs.python.org/3/library/venv.html)
- [Installing packages (Python Packaging User Guide)](https://packaging.python.org/en/latest/tutorials/installing-packages/)
- [pytest — Get started](https://docs.pytest.org/en/stable/getting-started.html)
- [pytest — Fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [pytest — Parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- [pytest — monkeypatch](https://docs.pytest.org/en/stable/how-to/monkeypatch.html)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
