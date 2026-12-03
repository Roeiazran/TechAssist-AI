# M08 — Document ingestion and chunking with provenance

**Status:** Not started  **Estimated duration:** 2 days (~4 h)

## Learning topics

**Prerequisite:** M07.

### Before implementation

**Concepts**
- RAG in one picture: indexing (load → split → embed → store) and query (retrieve → augment → generate).
- Chunking trade-offs: size, overlap, splitting on headings, and never splitting a table.
- Provenance: document id, version, section and content hash on every chunk. Without it there are no trustworthy citations.
- Stable chunk ids make re-ingestion idempotent and evaluation reproducible.

**Python**
- **`pathlib.Path.glob` / `rglob`** to walk a folder; `suffix` and `stat().st_size` to filter type and size.
- **Generators with `yield`** to stream chunks instead of building huge lists.
- **`re`** to split Markdown on headings (`^#+ `, with `re.MULTILINE`).
- **`hashlib.sha256(text.encode()).hexdigest()`** for content hashes.

### During implementation

- Write three synthetic KB documents (VPN, MFA, printer) under `fixtures/kb/`.
- Reject unsupported files with a reason and keep going: one bad file must not stop the run.

## Implementation task

Implement `ingest(folder) -> list[Chunk]` with `Document`/`Chunk` dataclasses carrying provenance, Markdown splitting on headings with a maximum size and a small overlap, stable ids (`doc_id#index`), and an ingestion report of files accepted and rejected (with reasons).

## Acceptance criteria

- [ ] Running ingestion twice yields identical chunk ids and hashes.
- [ ] A non-text or oversized file is reported and skipped.
- [ ] A table in the fixtures is never split across chunks.
- [ ] Unit tests cover splitting, ids and rejection; they run offline.

## Learning resources

- [pathlib](https://docs.python.org/3/library/pathlib.html)
- [Generators (tutorial)](https://docs.python.org/3/tutorial/classes.html#generators)
- [re](https://docs.python.org/3/library/re.html)
- [Lewis et al. 2020 — Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- [IBM course 2, *Build RAG Applications: Get Started* — Module 1: Introduction to RAG (complementary, at your own pace)](https://www.coursera.org/learn/build-rag-applications-get-started)
- [IBM course 2, *Build RAG Applications: Get Started* — Module 3: Build RAG Apps with LlamaIndex (complementary, at your own pace)](https://www.coursera.org/learn/build-rag-applications-get-started)

## Personal notes

**Topics studied:**

**Learning assessment (ChatGPT):**

**Areas for practical reinforcement:**
