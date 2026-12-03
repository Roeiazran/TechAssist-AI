# M40 — Test suite, linting and continuous integration

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M39.

### Before implementation

**Concepts**
- Test pyramid for AI apps: unit, contract, abuse/security, opt-in live tests, evaluation.
- CI runs offline with no secrets; live tests are manual only.
- Linting as automated review.

**Python**
- **ruff:** check and format, choosing rule sets, fixing findings.
- **pytest markers and `-m`** to separate live tests; **`--cov`** is optional.
- **A `pyproject.toml` for tool settings** (written and explained by you now).

### During implementation

- Make CI fail on purpose once (a broken test), then fix it.

## Implementation task

Organise all tests, add ruff (config you write and understand), and create a GitHub Actions workflow that installs from your dependency file and runs ruff and pytest offline with read-only permissions. Pushing to GitHub requires your explicit approval. **Requires approval to install ruff.**

## Acceptance criteria

- [ ] One command runs all offline tests locally, and they pass.
- [ ] ruff passes.
- [ ] The CI workflow has no secrets and no live tests.
- [ ] You can explain every line of the workflow and of the configuration.

## Learning resources

- [pytest — markers](https://docs.pytest.org/en/stable/example/markers.html)
- [GitHub Actions](https://docs.github.com/en/actions)
- [GitHub Actions — secure use](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [Ruff](https://docs.astral.sh/ruff/)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
