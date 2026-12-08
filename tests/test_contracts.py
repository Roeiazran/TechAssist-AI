"""Contract tests: every adapter must behave like its port promises."""
import hashlib

import pytest

from techassist.adapters.mock.embeddings import MockEmbeddings
from techassist.adapters.mock.llm import MockLLM
from techassist.ports.embeddings import EmbeddingPort
from techassist.ports.errors import (
    ModeNotImplemented,
    ProviderError,
    ProviderUnavailable,
    QuotaExceeded,
)
from techassist.ports.llm import GenerationRequest, GenerationResult, LLMPort


LLM_ADAPTERS = [MockLLM]
EMBEDDING_ADAPTERS = [MockEmbeddings]


@pytest.fixture(params=LLM_ADAPTERS)
def llm(request):
    """One instance of each LLM adapter."""
    return request.param()


def test_llm_matches_port(llm):
    """Every LLM adapter matches the LLMPort contract."""
    assert isinstance(llm, LLMPort)


def test_llm_contract(llm):
    """Every LLM adapter returns the same GenerationResult for one request."""
    request = GenerationRequest(prompt="hello")
    result = llm.generate(request)

    assert isinstance(result, GenerationResult)
    assert isinstance(result.text, str) and result.text
    assert llm.generate(request) == result


def test_mock_llm_is_labelled_simulated():
    """MockLLM output is marked as simulated."""
    llm = MockLLM()
    request = GenerationRequest(prompt="hello")
    result = llm.generate(request)

    assert result.text.startswith("[SIMULATED]")
    assert result.simulated is True


@pytest.fixture(params=EMBEDDING_ADAPTERS)
def embedder(request):
    """One instance of each embedding adapter."""
    return request.param()


def test_embedder_matches_port(embedder):
    """Every embedding adapter matches the EmbeddingPort contract."""
    assert isinstance(embedder, EmbeddingPort)


def test_embedder_contract(embedder):
    """Every embedding adapter returns one float vector per text, same size."""
    texts = ["alpha", "beta", "gamma"]
    vectors = embedder.embed(texts)

    assert len(vectors) == len(texts)
    assert len({len(vector) for vector in vectors}) == 1
    for vector in vectors:
        assert vector
        assert all(isinstance(value, float) for value in vector)


def test_embedder_is_deterministic(embedder):
    """The same text always gives the same vector."""
    assert embedder.embed(["alpha"]) == embedder.embed(["alpha"])


def test_embedder_keeps_input_order(embedder):
    """Vectors come back in the same order as the input texts."""
    a, b = embedder.embed(["alpha", "beta"])

    assert embedder.embed(["beta", "alpha"]) == [b, a]


def test_mock_embeddings_values_and_size():
    """MockEmbeddings gives 8 values between 0 and 1 by default."""
    (vector,) = MockEmbeddings().embed(["alpha"])

    assert len(vector) == 8
    assert all(0.0 <= value <= 1.0 for value in vector)


def test_mock_embeddings_match_sha256():
    """Mock vectors come from SHA-256, so they are equal in every process."""
    digest = hashlib.sha256("alpha".encode("utf-8")).digest()
    (vector,) = MockEmbeddings().embed(["alpha"])

    assert vector == [byte / 255 for byte in digest[:8]]


@pytest.mark.parametrize("dimension", [0, 33])
def test_mock_embeddings_reject_bad_dimension(dimension):
    """A dimension outside 1-32 is rejected."""
    with pytest.raises(ValueError):
        MockEmbeddings(dimension)


@pytest.mark.parametrize(
    "error", [QuotaExceeded, ProviderUnavailable, ModeNotImplemented]
)
def test_errors_are_provider_errors(error):
    """Every specific provider error can be caught as ProviderError."""
    assert issubclass(error, ProviderError)
