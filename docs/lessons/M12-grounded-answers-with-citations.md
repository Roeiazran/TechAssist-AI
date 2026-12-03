# M12 — Grounded answers with citations and abstention

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M11.

### Before implementation

**Concepts**
- Grounding prompt: numbered sources `[S1]…`, answer only from them, cite every claim, and treat source text as data.
- Abstention: no relevant chunk above a score threshold means "not enough information", not a guess.
- Citation validation in code: a citation must refer to a chunk that was actually sent.
- Retrieval failure (an error) is different from no evidence (an empty result).

**Python**
- **Regular expressions with groups** to extract `[S\d+]` citations.
- **Dataclasses for results** (`Answer`, `Citation`) and `field(default_factory=list)`.
- **Raising versus returning:** errors raise, while "no evidence" returns an `Answer` with `abstained=True`.

### During implementation

- Test with a mock LLM that returns a fake `[S9]` citation.

## Implementation task

Implement `ask(question) -> Answer`: retrieve top-k with a threshold, build the grounding prompt, call the LLM, validate citations (drop unknown ones and add a warning), and abstain when there's no evidence or no valid citation is left.

## Acceptance criteria

- [ ] An out-of-KB question gives `abstained=True`.
- [ ] A fabricated citation is removed and a warning is recorded.
- [ ] A vector-store error surfaces as an error, not as "no evidence".
- [ ] Five real questions on the local model are answered with valid citations (live, noted).

## Learning resources

- [re — grouping](https://docs.python.org/3/library/re.html#regular-expression-syntax)
- [dataclasses.field](https://docs.python.org/3/library/dataclasses.html#dataclasses.field)
- [LangChain — retrieval](https://docs.langchain.com/oss/python/langchain/retrieval)
- [IBM course 2, *Build RAG Applications: Get Started* — Module 1: Introduction to RAG (complementary, at your own pace)](https://www.coursera.org/learn/build-rag-applications-get-started)
- [IBM course 3, *Vector Databases for RAG: An Introduction* — Module 2: Vector Databases for Recommendation Systems and RAG (complementary, at your own pace)](https://www.coursera.org/learn/vector-databases-for-rag-an-introduction)
- [IBM course 4, *Advanced RAG with Vector Databases and Retrievers* — Module 2: Build a Comprehensive RAG Application (complementary, at your own pace)](https://www.coursera.org/learn/advanced-rag-with-vector-databases-and-retrievers)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
