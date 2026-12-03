# M30 — Human-approved ticket proposals

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M29.

### Before implementation

**Concepts**
- Autonomy levels: advisory, semi-autonomous with approval, autonomous only for read-only actions.
- Approval enforced in the service, not in the prompt: "the user approved" in chat is not approval.
- A state machine (pending, approved, rejected, expired, created, failed), with TTL, idempotency keys and audit.
- LangGraph interrupts to pause for a decision and resume.

**Python**
- **`uuid.uuid4()`** for ids and idempotency keys.
- **`datetime` with `timezone.utc`** for TTLs.
- **SQLite `UNIQUE` constraints** to enforce idempotency at the database level.

### During implementation

- Write the abuse tests first: a double approve, approve after TTL, and a prompt asking to self-approve.

## Implementation task

Add a `propose_ticket` tool that only creates pending proposals, and `approve` / `reject` functions with a role check, TTL, idempotency key and an audit row per transition. Pause the graph with an interrupt before proposing.

## Acceptance criteria

- [ ] No path creates a ticket without a human approve (test).
- [ ] Two concurrent approves create one ticket (test).
- [ ] Approve after TTL fails.
- [ ] Every transition has an audit row.

## Learning resources

- [uuid](https://docs.python.org/3/library/uuid.html)
- [datetime](https://docs.python.org/3/library/datetime.html)
- [LangGraph — interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [LangChain — human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
- [IBM course 7, *Agentic AI with LangChain and LangGraph* — Module 3: Multi-Agent Systems and Agentic RAG with LangGraph (complementary, at your own pace)](https://www.coursera.org/learn/agentic-ai-with-langchain-and-langgraph)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
