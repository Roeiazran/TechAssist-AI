# M16 — Advanced retrieval II: parent-document and self-query with validation

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M15.

### Before implementation

**Concepts**
- Parent-document retrieval: search small chunks, return the larger parent section to the model.
- Self-query: the LLM turns "VPN guides for version 4" into a query plus a metadata filter.
- Validating LLM-generated filters: an allowlist of fields and operators, never a raw filter.

**Python**
- **Mapping child → parent** with a dict, and assembling parent text.
- **Validating generated structures with Pydantic** (`Literal` field names and operators).

### During implementation

- Feed self-query a malicious filter (an unknown field) and make sure it's rejected.

## Implementation task

Add parent-document retrieval (chunk → section) and a self-query step whose generated filter is validated against an allowlist before use. Measure on questions that contain conditions.

## Acceptance criteria

- [ ] Parent retrieval returns full sections while matching on small chunks.
- [ ] An invalid or unknown filter field is rejected, with a fallback to plain search and a warning.
- [ ] Results on condition-style questions are compared and noted.
- [ ] Unit tests run offline.

## Learning resources

- [Pydantic — models](https://docs.pydantic.dev/latest/concepts/models/)
- [LlamaIndex framework docs](https://developers.llamaindex.ai/python/framework/)
- [IBM course 4, *Advanced RAG with Vector Databases and Retrievers* — Module 1: Advanced Retrievers for RAG (complementary, at your own pace)](https://www.coursera.org/learn/advanced-rag-with-vector-databases-and-retrievers)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
