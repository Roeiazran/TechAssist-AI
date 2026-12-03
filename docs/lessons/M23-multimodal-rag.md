# M23 — Multimodal RAG: from screenshot to a grounded answer

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M22.

### Before implementation

**Concepts**
- Three multimodal-RAG strategies: verbalisation (image → text → text index), a shared embedding space, and late fusion.
- Rank fusion with RRF, because similarity scores from different models aren't comparable.
- The answer cites KB documents; the screenshot only shapes the query.

**Python**
- **Sorting with `key=`** and accumulating scores in a `dict` (`collections.defaultdict(float)`).
- **Composing use cases:** `ask(question, screenshot=None)` building on existing functions.

### During implementation

- Implement RRF once and unit-test it on a hand-computed example.

## Implementation task

Extend `ask()` to accept an optional screenshot: facts → enriched query → normal retrieval and citations. Implement `rrf_merge(lists, k=60)` and use it to merge text-query and facts-query results.

## Acceptance criteria

- [ ] A screenshot question returns an answer citing KB chunks.
- [ ] `not_visible` facts don't add invented terms to the query.
- [ ] `rrf_merge` matches a hand-computed example (test).
- [ ] Five multimodal questions are added to the gold set.

## Learning resources

- [collections.defaultdict](https://docs.python.org/3/library/collections.html#collections.defaultdict)
- [Sorting how-to](https://docs.python.org/3/howto/sorting.html)
- [IBM course 5, *Build Multimodal Generative AI Applications* — Module 3: Advanced Multimodal Applications (complementary, at your own pace)](https://www.coursera.org/learn/build-multimodal-generative-ai-applications)
- [IBM course 10, *RAG and Agentic AI Capstone Project* — Module 2: Design a Multimodal RAG System (complementary, at your own pace)](https://www.coursera.org/learn/rag-and-agentic-ai-capstone-project)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
