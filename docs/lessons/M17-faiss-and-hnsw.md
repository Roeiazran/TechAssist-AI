# M17 — FAISS and HNSW: speed versus recall

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M15.

### Before implementation

**Concepts**
- FAISS is a library, not a database: vectors live in memory, and metadata lives elsewhere.
- Index types: Flat (exact), IVF, HNSW (graph), PQ (compressed).
- HNSW parameters (`M`, `efSearch`) and measuring recall@k against an exact Flat index.

**Python**
- **`numpy.float32` arrays** as FAISS expects them.
- **`timeit` / `perf_counter`** for micro-benchmarks.
- **Mapping FAISS integer ids to chunk ids** with a list or dict.

### During implementation

- Generate extra synthetic chunks if needed so differences become visible.

## Implementation task

In `experiments/faiss_benchmark.py`, index the same embeddings in FAISS Flat and HNSW, measure recall@5 and query time across a few `efSearch` values, and compare with Chroma. Decide whether the project needs FAISS (expected: no, keep Chroma) and record why. **Requires approval to install faiss-cpu.**

## Acceptance criteria

- [ ] Recall@5 of HNSW versus Flat is reported for at least three `efSearch` values.
- [ ] Query timings are measured, not estimated.
- [ ] The decision and its reasons are noted.
- [ ] The core package does not depend on FAISS.

## Learning resources

- [FAISS](https://faiss.ai/)
- [Faiss indexes (wiki)](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes)
- [timeit](https://docs.python.org/3/library/timeit.html)
- [IBM course 4, *Advanced RAG with Vector Databases and Retrievers* — Module 2: Build a Comprehensive RAG Application (complementary, at your own pace)](https://www.coursera.org/learn/advanced-rag-with-vector-databases-and-retrievers)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
