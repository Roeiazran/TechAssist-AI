"""Tests for run-mode selection (TECHASSIST_MODE)."""
import pytest

from techassist.adapters.mock.embeddings import MockEmbeddings
from techassist.adapters.mock.llm import MockLLM
from techassist.config import get_adapters
from techassist.ports.errors import ModeNotImplemented


def test_default_mode_is_mock(monkeypatch):
    """With TECHASSIST_MODE unset, the mock adapters are returned."""
    monkeypatch.delenv("TECHASSIST_MODE", raising=False)
    llm, embeddings = get_adapters()

    assert isinstance(llm, MockLLM)
    assert isinstance(embeddings, MockEmbeddings)


def test_explicit_mock_mode(monkeypatch):
    """TECHASSIST_MODE=mock returns the mock adapters."""
    monkeypatch.setenv("TECHASSIST_MODE", "mock")
    llm, embeddings = get_adapters()

    assert isinstance(llm, MockLLM)
    assert isinstance(embeddings, MockEmbeddings)


@pytest.mark.parametrize("mode", ["demo", "local", "ibm_cloud"])
def test_unimplemented_modes_raise(monkeypatch, mode):
    """Known modes without adapters fail closed instead of using mocks."""
    monkeypatch.setenv("TECHASSIST_MODE", mode)

    with pytest.raises(ModeNotImplemented):
        get_adapters()


def test_unknown_mode_raises(monkeypatch):
    """An unknown TECHASSIST_MODE value is rejected."""
    monkeypatch.setenv("TECHASSIST_MODE", "prod")

    with pytest.raises(ValueError):
        get_adapters()
