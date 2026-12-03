# M10 — A Chroma vector store adapter

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M09.

### Before implementation

**Concepts**
- Vector databases versus traditional databases: similarity queries versus exact matches.
- Chroma concepts: collections, ids, documents, metadatas, embeddings, `where` filters, persistence.
- Approximate nearest neighbour (HNSW) in Chroma: fast, and occasionally misses a true neighbour.
- Versioned collection names that encode the embedding model.

**Python**
- **Working with a client object:** create once, pass it in (dependency injection), don't create per call.
- **dicts for metadata**, and keeping values to simple types (str, int, float, bool).
- **Comprehensions** to build parallel lists (`ids`, `documents`, `metadatas`).

### During implementation

- Persist to `data/chroma/`, and add `data/` to `.gitignore` (local runtime data, not source).
- Compare Chroma results with your M09 brute-force results on the same questions.

## Implementation task

Define `VectorStorePort` (`upsert`, `search(vector, k, where)`, `delete_document`) and implement it with persistent Chroma. Index the M08 chunks with the M09 embeddings, and search with an optional metadata filter (for example `product`). **Requires approval to install chromadb.**

## Acceptance criteria

- [ ] A search returns chunks with provenance and scores.
- [ ] A `where` filter limits results to one product.
- [ ] Results broadly match the M09 brute-force top-k; differences are noted.
- [ ] Tests run with an in-memory or temporary collection and mock embeddings.

## Learning resources

- [Chroma — introduction](https://docs.trychroma.com/docs/overview/introduction)
- [Chroma — add data](https://docs.trychroma.com/docs/collections/add-data)
- [Chroma — query and get](https://docs.trychroma.com/docs/querying-collections/query-and-get)
- [Python tutorial — list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [IBM course 3, *Vector Databases for RAG: An Introduction* — Module 1: Introduction to Vector Databases and Chroma DB (complementary, at your own pace)](https://www.coursera.org/learn/vector-databases-for-rag-an-introduction)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
