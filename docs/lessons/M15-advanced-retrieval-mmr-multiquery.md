# M15 — Advanced retrieval I: MMR and multi-query

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M12.

### Before implementation

**Concepts**
- Maximal Marginal Relevance: relevance plus diversity, so you don't get five near-identical chunks.
- Multi-query: the LLM rewrites the question several ways, and results are merged and de-duplicated.
- Every extra step costs latency and tokens; adopt it only if measured quality improves (M18).

**Python**
- **Implementing MMR with NumPy** (a greedy loop over candidates).
- **Order-preserving de-duplication** with a `seen` set or `dict.fromkeys`.
- **`itertools.chain`** to flatten result lists.

### During implementation

- Keep the basic retriever as the default until M18 proves otherwise.

## Implementation task

Add two retrieval strategies behind a `retriever` setting: MMR (your own implementation) and multi-query (LLM rewrites, then merge). Compare their top-5 results with the basic retriever on 10 questions.

## Acceptance criteria

- [ ] MMR returns less redundant chunks on a test with duplicate content.
- [ ] Multi-query de-duplicates and keeps the best score per chunk.
- [ ] A side-by-side comparison on 10 questions is noted.
- [ ] Both strategies are unit-tested with mock embeddings and a mock LLM.

## Learning resources

- [itertools](https://docs.python.org/3/library/itertools.html)
- [LangChain — retrieval](https://docs.langchain.com/oss/python/langchain/retrieval)
- [IBM course 4, *Advanced RAG with Vector Databases and Retrievers* — Module 1: Advanced Retrievers for RAG (complementary, at your own pace)](https://www.coursera.org/learn/advanced-rag-with-vector-databases-and-retrievers)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
