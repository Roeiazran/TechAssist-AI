# ADR-0001: Ports and adapters, run modes and fail-closed provider selection

**Status:** Accepted
**Date:** 2026-12-05
**Milestone:** M00

## Context

TechAssist AI builds on existing foundation models. Over the project it will use a mock, a scripted demo, local models through Ollama and IBM watsonx in the cloud, and it must stay open to other providers later. Each provider has its own API, failure modes and cost.

If application code called a provider directly:
- switching or adding a provider would mean changing the core logic;
- tests would need a network, a running model or an API key;
- a failing or misconfigured live provider could be hidden by a quiet fallback to fake answers, so a user could take a simulated answer for a real one.

Cost is also a risk (Denial of Wallet): code that can reach a paid provider by accident, or keep retrying, can spend money nobody approved.

## Decision

1. **Ports and adapters.** The application depends only on small contracts in `techassist/ports/`:
   - `LLMPort.generate(GenerationRequest) -> GenerationResult`
   - `EmbeddingPort.embed(list[str]) -> list[list[float]]`

   Ports are `typing.Protocol` classes (structural typing), so an adapter matches by shape without inheriting from or importing the port. Requests and results are frozen dataclasses. Every request carries an output limit (`max_output_tokens`).

2. **Adapters implement ports.** Each provider lives in `techassist/adapters/<provider>/`. The first adapters are deterministic mocks: `MockLLM` labels its text `[SIMULATED]` and sets `simulated=True`, and `MockEmbeddings` derives vectors from SHA-256, so they are the same in every process.

3. **One place selects adapters.** `techassist/config.py` reads `TECHASSIST_MODE` into a closed `RunMode` enum (`mock`, `demo`, `local`, `ibm_cloud`) and is the only module that imports adapters. The default is `mock`.

4. **Fail closed.** A known mode without adapters raises `ModeNotImplemented`, and an unknown value raises `ValueError`. Selection never falls back to the mocks.

5. **One error hierarchy.** Provider errors subclass `ProviderError` (`QuotaExceeded`, `ProviderUnavailable`, `ModeNotImplemented`), so callers can handle every provider failure in one place or a specific one on its own. Messages never contain secrets.

6. **Contract checks.** Every adapter must pass the same checks as the mocks (`check_m0.py` for now).

## Consequences

**Positive**
- Providers can be added or swapped by writing an adapter and a `RunMode` branch, without touching application logic.
- Development and tests run offline, at zero cost, with no keys.
- Simulated output is always labelled, and live-mode failures are visible instead of hidden.

**Negative / trade-offs**
- `Protocol` checks method names only at runtime (`isinstance`), not signatures or return types, so correctness depends on the contract checks.
- An extra layer of indirection and more small files than direct provider calls.
- Mock vectors are hash-based and have no semantic meaning; retrieval quality can only be judged with a real embedding model.

## Alternatives considered

- **Calling provider SDKs directly from application code:** simpler at first, but it couples the core to one vendor and makes offline testing hard.
- **Abstract base classes instead of `Protocol`:** they enforce implementation at instantiation, but every adapter must inherit from and import the base class, which couples adapters to the core.
- **Falling back to the mock when a live provider fails:** convenient, but it hides failures and can pass simulated answers off as real ones.
