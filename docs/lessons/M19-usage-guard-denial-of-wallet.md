# M19 — Usage guard: limits, kill switch and an atomic daily budget

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M12.

### Before implementation

**Concepts**
- Denial of Wallet: traffic or loops that burn quota or money.
- The provider's hard quota is the primary boundary; application limits are a second layer.
- Limits at the boundary: input length, output tokens, context size.
- Atomic reservation: reserve the maximum cost before a call, settle after, so concurrent requests cannot overspend.
- Kill switch, and failing closed on quota or provider errors.

**Python**
- **`sqlite3`:** connections, `BEGIN IMMEDIATE` transactions, parameterised queries (`?`).
- **`threading` / `concurrent.futures.ThreadPoolExecutor`** to test concurrent requests.
- **Context managers** (`with conn:`) for commit and rollback.

### During implementation

- Write the concurrency test first: 20 threads, a budget for 5 calls.

## Implementation task

Implement a `UsageGuard` used by every live call: input and output limits, a `TECHASSIST_LIVE_ENABLED` kill switch, and a daily token budget in SQLite with atomic reservation and settlement. Map `QuotaExceeded` and `ProviderUnavailable` to clear fail-closed messages.

## Acceptance criteria

- [ ] 20 concurrent calls with a budget for 5 → exactly 5 succeed (test).
- [ ] Kill switch off → no live call is made (test with a counting mock).
- [ ] An oversized input is rejected before any model call.
- [ ] Quota exhausted → a clear message; no fallback to another provider.

## Learning resources

- [sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [watsonx.ai pricing (free tier)](https://www.ibm.com/products/watsonx-ai/pricing)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
