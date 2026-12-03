# M26 — A tickets database and safe data tools

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M25.

### Before implementation

**Concepts**
- Built-in data agents (DataFrame, SQL) and their risks: model-written code or SQL, over-broad access.
- Safer alternative: predefined, parameterised query tools over a read-only connection.
- A correct-looking number is not a correct number; verify against known answers.

**Python**
- **SQLite schema design:** `CREATE TABLE`, constraints, indexes.
- **Read-only connections:** `sqlite3.connect("file:tickets.db?mode=ro", uri=True)`.
- **Parameterised queries** (`?`) against SQL injection; `LIMIT`.

### During implementation

- Try the course's SQL agent only in the lab, not in the product.

## Implementation task

Create a synthetic `tickets` SQLite table and two tools: `get_ticket_status(ticket_id)` and `count_tickets(status, category)` (enum arguments), both on a read-only connection. Add them to the M25 loop.

## Acceptance criteria

- [ ] Writing through the tool connection fails (test).
- [ ] An injection-style argument is rejected or harmless (test).
- [ ] Answers match known counts on the synthetic data.
- [ ] No free-form SQL from the model is ever executed.

## Learning resources

- [sqlite3 — URI and read-only mode](https://docs.python.org/3/library/sqlite3.html#sqlite3.connect)
- [sqlite3 — placeholders](https://docs.python.org/3/library/sqlite3.html#sqlite3-placeholders)
- [IBM course 6, *Fundamentals of Building AI Agents* — Module 3: Using Built-in Agents in LangChain (complementary, at your own pace)](https://www.coursera.org/learn/fundamentals-of-building-ai-agents)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
