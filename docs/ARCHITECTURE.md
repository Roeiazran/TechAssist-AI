# TechAssist AI — Architecture and product specification

Status: proposed, pre-implementation | Version 0.3 (IBM path) | 2026-12-02
Supersedes v0.2 (Microsoft Foundry–centred; its archive was later removed from the project).

## 1. Purpose
An independent portfolio project: an enterprise-style **technical support assistant**. It answers technical questions from a synthetic or properly licensed knowledge base with verifiable citations, ingests documentation, analyses error messages and logs, analyses screenshots (and optionally short audio), uses tools and agents (including tools exposed over MCP), and **proposes** support tickets that are created only after explicit human approval. It evaluates retrieval, answer quality and agent behaviour, and demonstrates professional engineering practice.

It applies the knowledge of the IBM RAG and Agentic AI Professional Certificate to a different problem. It is **not** the IBM capstone, which stays a separate graded activity.

## 2. Scope
| Tier | Milestones | Content |
|---|---|---|
| **MVP** | M00–M20 | Contracts and mocks, structured triage, ingestion with provenance, Chroma vector search, grounded answers with citations and abstention, small evaluation script, usage guard (Denial of Wallet), labelled demo mode and a local Gradio UI |
| **Extended** | M21–M39 | Screenshot facts, read-only tools with a bounded loop, LangGraph workflow, human-approved tickets, one isolated framework comparison, MCP server/client for KB search, request tracing and token accounting |
| **Release** | M40–M42 | Tests, lint, CI and container (deployment only after `APPROVE DEPLOYMENT` and verification); portfolio packaging |

**Non-goals:** training or fine-tuning foundation models, real ITSM integration, remote command execution, autonomous production changes, microservices, combining every agent framework in production, mandatory paid hosting, image or video generation features.

## 3. Architecture
```mermaid
flowchart TD
  UI[Interfaces: CLI · Gradio local UI · optional FastAPI] --> APP[Application use cases: triage · ingest · ask · diagnose · propose_ticket]
  APP --> DOM[Domain: validation · policies · ticket state machine · idempotency]
  APP --> GOV[UsageGovernor + InputPolicy: quotas · rate limits · kill switch · fail closed]
  APP --> ORCH[Orchestration port → LangGraph graph]
  APP --> LLM[LLMPort]
  APP --> EMB[EmbeddingPort]
  APP --> VIS[VisionPort / SpeechPort]
  APP --> RET[RetrievalPort / VectorStorePort]
  APP --> TIX[TicketStorePort]
  ORCH --> TOOLS[Allowlisted tools] --> MCPC[MCP client] --> MCPS[TechAssist MCP server - FastMCP]
  LLM --> A1[mock] & A2[demo fixtures] & A3[Ollama / HF local] & A4[watsonx.ai Runtime]
  EMB --> E1[mock] & E2[sentence-transformers local] & E3[watsonx.ai embeddings]
  RET --> V1[Chroma primary] & V2[FAISS experiment]
  TIX --> S1[SQLite sandbox]
  APP --> OBS[Structured traces · token accounting · evaluation reports]
```
**Principles:**
- Modular monolith in Python with clean architecture and dependency inversion: use cases depend on ports, never on provider SDKs or frameworks.
- Frameworks (LangChain, LangGraph) live inside adapters and the orchestration layer.
- A port is added only when it has at least two real implementations or a genuine testing need.
- Every external adapter must pass the same contract tests as its mock.

## 4. Technology decisions (proposed; final ADRs at each milestone)
| Concern | Primary choice | Also covered (education / experiment) | Rationale |
|---|---|---|---|
| Language/runtime | Python (system Python for M00; dependencies pinned from M01 in `requirements.txt`) | — | Required by IBM path |
| LLM orchestration | Plain Python use cases (M00–M26); **LangGraph** for the workflow (M27+); LangChain components optional inside adapters | CrewAI, AG2 (AutoGen), BeeAI in `experiments/` (M32–M34); LlamaIndex experiment (M14) | Courses 6–9 centre on LangChain/LangGraph; LangGraph gives explicit state, interrupts (HITL) and persistence |
| Cloud LLM | IBM watsonx.ai Runtime (Lite) — candidate | — | Taught in the program; hard monthly quota. **Account billing exposure unresolved** (§7) |
| Local LLM | Ollama (optional) or Hugging Face Transformers | — | Zero cloud cost; default for real inference from M02; subject to hardware and licence checks |
| Embeddings | sentence-transformers (local) behind `EmbeddingPort`; watsonx.ai embeddings optional | — | Local embeddings keep indexing free; index name encodes the embedding model |
| Vector store | **Chroma** (persistent, metadata filters) | FAISS (optional experiment) | Course 3/4 coverage; Chroma fits provenance and filters |
| Multimodal | Vision-language model behind `VisionPort` (watsonx if available on Lite, else local); Whisper local (optional) | Image/video generation: course labs only | Course 5; generation has no product use |
| Agent protocol | MCP via **FastMCP** server and client (stdio default) | Streamable HTTP only with authentication | Course 9 |
| UI / API | **Gradio** local UI (M13); FastAPI optional | Flask in course labs; Streamlit considered at M41 for hosting | Use what the lessons teach; the hosting UI is decided at M41 from the §7 evidence (Streamlit Community Cloud is the only verified free general-purpose host found) |
| Data | Pydantic schemas; SQLite (tickets, quotas, metadata) | — | Simple, testable, local |
| Quality | pytest, ruff, contract tests, gold-set evaluation | — | — |
| Delivery | Docker image; GitHub Actions CI **offline by default** | — | No secrets or paid calls in CI |

## 5. Run modes
| Mode | Behaviour | Cost |
|---|---|---|
| `mock` | Deterministic adapters for tests and CI; no network, no credentials | 0 |
| `demo` | Prepared scenarios; every answer labelled **"SIMULATED — not live AI"** | 0 |
| `local` | Real inference via Ollama or HF on the learner's machine; models chosen after hardware, licence and memory checks | 0 cloud |
| `ibm_cloud` | Real inference via watsonx.ai Runtime Lite through server-side credentials | Free quota; account-level exposure unresolved |
| `future` | Reserved adapter slot (e.g. Microsoft Foundry); **not implemented** | — |
A live-mode failure (quota exhausted, provider unavailable, kill switch) **fails closed** with a clear message and may *offer* the labelled demo. It never silently substitutes simulated or paid answers.

## 6. Data and API contracts (proposed)
- `Document {id, title, source_uri, license, version, content_hash}`; `Chunk {id (stable), doc_id, text, page|section, chunk_index, metadata}`.
- `Triage {category, severity, summary, missing_information[]}` validated with Pydantic.
- `Answer {text, citations[{doc_id, chunk_id, locator}], abstained, warnings[], mode}`. Every citation must reference a chunk actually supplied; retrieval failure ≠ "no evidence".
- `ScreenshotFacts {visible_error_code|not_visible, application, summary, uncertainties[]}`.
- `TicketProposal {id, snapshot, status: pending|approved|rejected|expired|created|failed, idempotency_key, ttl, audit[]}`; only an authorised human transition reaches `approved`, enforced in the service.
- Use-case functions: `triage`, `ask`, ticket `propose`/`approve`/`reject`. An HTTP API (FastAPI) is optional and is added only if and when the learner chooses.

## 7. Cost, abuse prevention and deployment
**Denial of Wallet is a first-class requirement.** Layers:
1. **Provider hard quota (primary).** Per IBM documentation, watsonx.ai Runtime Lite includes 300,000 tokens/month, a 2 requests/second limit, and "can't exceed the limits of the plan". The IBM Cloud FAQ says reaching a Lite limit "suspends the service for that month".
2. **Application controls (secondary).** Per-user and global rate limits; daily and monthly token budgets with atomic reservation; concurrency caps; limits on input size, uploads, `max_new_tokens`, conversation length and retrieved context; bounded agent steps, tool calls, retries and timeouts; emergency kill switch.
3. **Credential hygiene.** Server-side keys only, least privilege, never in browser, repo, logs or prompts.

**Unresolved (blocks live public deployment):** new IBM Cloud accounts are Pay-As-You-Go and require a credit card. No hard account-level spending cap was found, only spending notifications. Lite instances may be deleted after 30 days without development activity. Public-portfolio terms of use were not found. Free Hugging Face accounts cannot create CPU Gradio or Docker Spaces. Streamlit Community Cloud is free but Streamlit-only, and its local disk may not persist quota counters.

**Capacity (calculation):** 300,000 tokens ÷ about 3,000 tokens per grounded answer ≈ **100 live answers per month** (about 3 per day). That's enough for an owner-gated showcase, not for open public traffic.

**Hosting evidence (checked 2026-12-02):**
| | Streamlit Community Cloud | Hugging Face Spaces (free account) |
|---|---|---|
| Cost | Free; no paid tier found | CPU Basic is free, but creating a Gradio or Docker Space on compute requires a paid plan; free accounts can host up to 2 Gradio Spaces on ZeroGPU |
| Resources | About 2.7 GB RAM ("as of February 2024", may change) | CPU Basic 2 vCPU / 16 GB / 50 GB ephemeral disk |
| Sleep | After 12 h without traffic | Free hardware after about 48 h |
| Limits | Streamlit apps only; hosted in the US; one private app | Gradio only on ZeroGPU; daily GPU quota per visitor |
| Billing risk | None found | Paid hardware bills per minute; avoid any upgrade |

**Deployment options:**
- **A. Streamlit CC, demo mode only** (default; check terms first).
- **B. Streamlit CC + watsonx Lite, owner-gated or with a tiny daily budget** (BLOCKED).
- **C. HF ZeroGPU Gradio Space with a small open model** (unverified).
- **D. Local live run + recorded video** (always possible).

Paid hosting or inference is rejected unless the learner explicitly approves it.

**Verification checklist (must be closed before `APPROVE DEPLOYMENT` for live mode):**
1. Can a Pay-As-You-Go account with only Lite services ever be charged, and how can accidental paid-plan creation be prevented (IAM restrictions)?
2. Is a hard spending limit available on IBM Cloud?
3. Which watsonx models and APIs (chat, embeddings, vision) does Lite include, and in which regions?
4. Do the Lite inactivity-deletion rules apply to Pay-As-You-Go accounts?
5. Do IBM's terms allow a public portfolio app on Lite?
6. Streamlit Community Cloud: terms for public AI demos, secret safety, storage persistence.
7. HF ZeroGPU: free-account eligibility, no owner billing, model licence.
8. IBM Skills Network lab credentials must not be used outside the course labs.

Sources: [watsonx.ai pricing](https://www.ibm.com/products/watsonx-ai/pricing), [watsonx.ai Runtime plans](https://www.ibm.com/docs/en/watsonx/saas?topic=cloud-watsonxai-runtime-plans), [IBM Cloud account types](https://cloud.ibm.com/docs/account?topic=account-accounts-types), [IBM Cloud account FAQ](https://cloud.ibm.com/docs/account?topic=account-accountfaqs), [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud), [HF Spaces](https://huggingface.co/docs/hub/spaces-overview), [HF ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu).

**Default plan:** public deployment of **demo mode only**, plus optional owner-gated live mode. Live public mode stays **BLOCKED** until the checklist above is closed and the learner gives `APPROVE DEPLOYMENT`.

## 8. Quality and security
- Unit tests for domain logic; contract tests for adapters against mocks; abuse tests (concurrent quota, oversized inputs, malicious files, injection, provider failure, kill switch); opt-in live integration tests.
- Retrieval and answer evaluation are separate, versioned gold sets; the agent is evaluated on its trajectory, and forbidden actions are asserted to be 0.
- Structured traces with correlation IDs, token accounting and redaction.
- Treat documents, images, audio, logs, tool outputs and MCP servers as untrusted.

## 9. Repository layout (target; created only at the approved milestone)
```text
TechAssist-AI/
  CLAUDE.md  README.md (M42)
  docs/ARCHITECTURE.md  docs/lessons/  docs/adr/ (when needed)
  src/techassist/{domain,application,ports,adapters,orchestration,interfaces}/
  tests/  fixtures/ (synthetic)  evaluation/  experiments/ (M14, M17, M32–M34; isolated)  .github/workflows/ (M40)
```

## 10. Delivery gates
Milestones M00–M42 are the lessons in `docs/lessons/`. Each requires the learner's study of its topics, explicit approval for any install or download, the learner's own implementation of the numbered steps in the host lesson's section 7 (Claude reviews and explains; it writes code only on explicit request), checks, a learner explanation and modification, learner sign-off, and an honest commit only on request. Deployment additionally requires `APPROVE DEPLOYMENT`.

## 11. Changes from the previous (Microsoft) architecture
| Area | v0.2 (Microsoft) | v0.3 (IBM) |
|---|---|---|
| Model platform | Microsoft Foundry | Provider ports: mock / demo / local / watsonx.ai; Foundry reserved as a future adapter |
| Retrieval | Azure AI Search / Foundry IQ | Chroma (primary), FAISS (experiment), local embeddings |
| Extraction | Content Understanding / Document Intelligence | Loaders and chunking with provenance; VLM for screenshots |
| Agents | Foundry Agent Service / Agent Framework | LangGraph (primary); CrewAI, AG2, BeeAI as isolated experiments |
| MCP | Foundry MCP tool | FastMCP server + Python client |
| Hosting | Azure Container Apps (candidate) | Free-tier demo hosting under evaluation; Docker for reproducibility |
| Identity/security | Entra ID, managed identity, RBAC | Server-side secrets, least-privilege keys, mandatory DoW governor |
| Run modes | demo / local / azure | mock / demo / local / ibm_cloud / future |
Unchanged: product vision, the learning-first gates, human approval for state changes, honest evaluation and the no-fabrication rules.
