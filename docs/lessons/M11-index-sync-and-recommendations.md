# M11 — Keeping the index in sync, plus "similar documents"

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M10.

### Before implementation

**Concepts**
- CRUD on a vector store: add versus upsert, update metadata, delete by id or filter.
- Ghost chunks: stale vectors that keep producing wrong answers after a document changes.
- Item-to-item recommendation uses the same mechanism as retrieval.

**Python**
- **`set` operations** (difference, intersection) to compute what to add, update and delete.
- **Idempotent functions:** running twice gives the same state.
- **`tempfile.TemporaryDirectory`** for tests that need a real folder.

### During implementation

- Simulate a document update (one section changed, one removed) and sync.

## Implementation task

Implement `sync_index(folder)`: compute new, changed and removed chunks by id and hash; upsert or delete accordingly; print a summary. Add `similar_documents(doc_id, k)` that recommends related KB articles.

## Acceptance criteria

- [ ] Syncing twice in a row changes nothing the second time.
- [ ] After removing a section, its chunk can no longer be retrieved.
- [ ] Changed text gets a new embedding (verified by test).
- [ ] `similar_documents` never returns the input document itself.

## Learning resources

- [Python tutorial — sets](https://docs.python.org/3/tutorial/datastructures.html#sets)
- [tempfile](https://docs.python.org/3/library/tempfile.html)
- [Chroma — add data](https://docs.trychroma.com/docs/collections/add-data)
- [IBM course 3, *Vector Databases for RAG: An Introduction* — Module 2: Vector Databases for Recommendation Systems and RAG (complementary, at your own pace)](https://www.coursera.org/learn/vector-databases-for-rag-an-introduction)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
