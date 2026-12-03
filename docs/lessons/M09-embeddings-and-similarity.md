# M09 — Embeddings and similarity search by hand

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M08.

### Before implementation

**Concepts**
- Embeddings map text to vectors so that similar meaning gives nearby vectors.
- Cosine similarity, dot product and Euclidean distance; when they rank the same (normalised vectors).
- The same embedding model must be used for indexing and querying; changing the model means re-indexing.
- Brute-force top-k search as the baseline before any database.

**Python**
- **NumPy arrays:** `np.array`, `@` for dot products, `np.linalg.norm`, broadcasting a query against a matrix.
- **`np.argsort`** for top-k, and why vectorised code beats Python loops.
- **Loading a local embedding model** with sentence-transformers (first run downloads the model).

### During implementation

- Compute cosine for two tiny vectors by hand, then check it with NumPy.
- Record the embedding model name and vector dimension.

## Implementation task

Implement a `SentenceTransformerEmbeddings` adapter (an `EmbeddingPort`) and a brute-force `search(query, chunks, k)` using NumPy cosine similarity over the M08 chunks. Print the top-3 chunks with provenance for a few questions. **Requires approval: install numpy and sentence-transformers and download one small embedding model.**

## Acceptance criteria

- [ ] A unit test checks cosine on hand-computed vectors.
- [ ] The adapter passes the embedding contract test (dimension, order, determinism), behind the `live` marker.
- [ ] Top-3 results with provenance are printed for 5 questions; the observations are noted.
- [ ] The model name and dimension are recorded.

## Learning resources

- [NumPy — absolute beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [NumPy — broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- [Sentence Transformers](https://www.sbert.net/)
- [IBM course 3, *Vector Databases for RAG: An Introduction* — Module 1: Introduction to Vector Databases and Chroma DB (complementary, at your own pace)](https://www.coursera.org/learn/vector-databases-for-rag-an-introduction)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
