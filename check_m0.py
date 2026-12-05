"""M00 contract checks: run `python3 check_m0.py`."""
import hashlib
import os

from techassist.adapters.mock.embeddings import MockEmbeddings
from techassist.adapters.mock.llm import MockLLM
from techassist.config import get_adapters
from techassist.ports.embeddings import EmbeddingPort
from techassist.ports.errors import (
    ModeNotImplemented,
    ProviderError,
    ProviderUnavailable,
    QuotaExceeded,
)
from techassist.ports.llm import GenerationRequest, GenerationResult, LLMPort


def check_errors():
    """Every specific error is a ProviderError."""
    assert issubclass(QuotaExceeded, ProviderError)
    assert issubclass(ProviderUnavailable, ProviderError)
    assert issubclass(ModeNotImplemented, ProviderError)


def check_mock_llm():
    """MockLLM is labelled as simulated and deterministic."""
    llm = MockLLM()
    request = GenerationRequest(prompt="hello")
    result = llm.generate(request)

    assert isinstance(result, GenerationResult)
    assert result.text.startswith("[SIMULATED]")
    assert result.simulated is True
    assert llm.generate(request) == result


def check_mock_embeddings():
    """MockEmbeddings gives one fixed-size, reproducible vector per text."""
    embeddings = MockEmbeddings()
    vectors = embeddings.embed(["alpha", "beta"])

    assert len(vectors) == 2
    for vector in vectors:
        assert len(vector) == 8
        for value in vector:
            assert isinstance(value, float)
            assert 0.0 <= value <= 1.0

    assert embeddings.embed(["alpha"]) == embeddings.embed(["alpha"])
    assert vectors[0] != vectors[1]

    # A value computed independently with SHA-256 cannot depend on the
    # process, so a match proves the vector is the same in every run.
    first_byte = hashlib.sha256("alpha".encode("utf-8")).digest()[0]
    assert vectors[0][0] == first_byte / 255


def check_ports():
    """The mocks match the port contracts."""
    assert isinstance(MockLLM(), LLMPort)
    assert isinstance(MockEmbeddings(), EmbeddingPort)


def check_config():
    """Unset mode gives the mocks; other modes fail closed."""
    os.environ.pop("TECHASSIST_MODE", None)
    llm, embeddings = get_adapters()
    assert isinstance(llm, MockLLM)
    assert isinstance(embeddings, MockEmbeddings)

    for mode in ("demo", "local", "ibm_cloud"):
        os.environ["TECHASSIST_MODE"] = mode
        try:
            get_adapters()
        except ModeNotImplemented:
            pass
        else:
            raise AssertionError(f"mode '{mode}' should raise")
        finally:
            os.environ.pop("TECHASSIST_MODE", None)


if __name__ == "__main__":
    check_errors()
    check_mock_llm()
    check_mock_embeddings()
    check_ports()
    check_config()
    print("M00 checks passed")
