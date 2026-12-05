"""Run-mode selection: the only place that chooses and imports adapters."""
import os
from enum import Enum

from techassist.adapters.mock.embeddings import MockEmbeddings
from techassist.adapters.mock.llm import MockLLM
from techassist.ports.embeddings import EmbeddingPort
from techassist.ports.errors import ModeNotImplemented
from techassist.ports.llm import LLMPort


class RunMode(Enum):
    """The allowed values of TECHASSIST_MODE."""

    MOCK = "mock"
    DEMO = "demo"
    LOCAL = "local"
    IBM_CLOUD = "ibm_cloud"


def get_adapters() -> tuple[LLMPort, EmbeddingPort]:
    """Return the LLM and embedding adapters for TECHASSIST_MODE.

    The mode defaults to mock. Raises ModeNotImplemented for a mode without
    adapters yet, and ValueError for an unknown mode. Never falls back.
    """
    mode = os.environ.get("TECHASSIST_MODE", "mock")
    run_mode = RunMode(mode)

    if run_mode is RunMode.MOCK:
        return MockLLM(), MockEmbeddings()

    raise ModeNotImplemented(
        f"Run mode '{run_mode.value}' is not implemented yet"
    )
