"""Port for text embeddings: the embedding contract."""
from typing import runtime_checkable, Protocol


@runtime_checkable
class EmbeddingPort(Protocol):
    """Contract that every embedding adapter must follow."""

    def embed(self, texts: list[str]) -> list[list[float]]:
        """Return one vector per text, in the same order as the input."""
