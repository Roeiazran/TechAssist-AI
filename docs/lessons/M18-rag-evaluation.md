# M18 — Measuring RAG: gold set, hit@k, MRR and citation validity

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M16.

### Before implementation

**Concepts**
- Evaluate retrieval separately from generation.
- Metrics: hit@k, recall@k, precision@k, MRR; citation validity; abstention accuracy.
- A gold set is a versioned file: answerable, unanswerable, multi-hop and injection questions.
- LLM-as-judge is optional and biased: a rubric, a fixed judge, and manual spot checks.

**Python**
- **JSON Lines reading and writing** for the gold set and results.
- **Small pure metric functions** (`hit_at_k`, `mrr`), tested on hand-computed examples.
- **`argparse` options** to choose the retriever strategy for a run.

### During implementation

- Compute two metrics by hand for three questions and compare with the script.

## Implementation task

Create `evaluation/gold_v1.jsonl` (15–20 items), and a script that runs each retrieval strategy (basic, MMR, multi-query, parent) and reports hit@k, MRR, citation validity and abstention accuracy, with dataset and model versions. Choose the default strategy from the results.

## Acceptance criteria

- [ ] Metric functions are unit-tested on hand-computed cases.
- [ ] The report includes gold-set version, index name, embedding model and LLM.
- [ ] The chosen default retriever is justified by the numbers in your notes.
- [ ] At least three failures are analysed (retrieval versus generation).

## Learning resources

- [json](https://docs.python.org/3/library/json.html)
- [statistics](https://docs.python.org/3/library/statistics.html)
- [LangChain — testing](https://docs.langchain.com/oss/python/langchain/test/index)
- [IBM course 1, *Develop Generative AI Applications: Get Started* — Module 3: Build a Generative AI Application with LangChain (complementary, at your own pace)](https://www.coursera.org/learn/develop-generative-ai-applications-get-started)
- [IBM course 3, *Vector Databases for RAG: An Introduction* — Module 2: Vector Databases for Recommendation Systems and RAG (complementary, at your own pace)](https://www.coursera.org/learn/vector-databases-for-rag-an-introduction)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
