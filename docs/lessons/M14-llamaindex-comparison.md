# M14 — The same RAG pipeline in LlamaIndex (isolated comparison)

**Status:** Not started  **Estimated duration:** 1–2 days (~3 h)

## Learning topics

**Prerequisite:** M12.

### Before implementation

**Concepts**
- LlamaIndex concepts: Documents, Nodes, node parsers, VectorStoreIndex, retrievers, query engines.
- LlamaIndex versus LangChain: data and retrieval focus versus general orchestration.
- RAG knowledge transfers across frameworks; only the API names change.

**Python**
- **Separate experiment dependencies:** `requirements-experiments.txt` so the core stays small.
- **Keeping experiments isolated:** an `experiments/` folder that the core package never imports.

### During implementation

- Use the same KB files and the same five questions as M12.

## Implementation task

In `experiments/llamaindex_rag.py`, build the same pipeline with LlamaIndex (local embeddings and the local LLM) and compare answers, code size and control over citations with your own `ask()`. **Requires approval to install llama-index packages.**

## Acceptance criteria

- [ ] The experiment runs on the five questions and prints answers with sources.
- [ ] A comparison table (answers, lines of code, what was easier or harder) is in your notes.
- [ ] Nothing in `techassist/` imports LlamaIndex.

## Learning resources

- [LlamaIndex framework docs](https://developers.llamaindex.ai/python/framework/)
- [IBM course 2, *Build RAG Applications: Get Started* — Module 3: Build RAG Apps with LlamaIndex (complementary, at your own pace)](https://www.coursera.org/learn/build-rag-applications-get-started)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
