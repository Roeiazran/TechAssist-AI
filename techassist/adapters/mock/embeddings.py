"""Mock embedding adapter: deterministic vectors from SHA-256, no real model."""
import hashlib


class MockEmbeddings:
    """Fake embedding model that turns each text into a fixed-size hash vector."""

    def __init__(self, dimension: int = 8):
        """Set the vector size; it must be between 1 and 32 (SHA-256 gives 32 bytes)."""
        if not 1 <= dimension <= 32:
            raise ValueError("Invalid dimension. Max = 32, Min = 1")
        self.dimension = dimension

    def embed(self, texts: list[str]) -> list[list[float]]:
        """Return one vector per text, in the same order as the input."""
        embeddings: list[list[float]] = []
        
        for text in texts:
            digest = hashlib.sha256(text.encode("utf-8")).digest()
            embeddings.append([byte / 255 for byte in digest[:self.dimension]])

        return embeddings
