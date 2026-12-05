"""Port for text generation: request, result and the LLM contract."""
from dataclasses import dataclass
from typing import Protocol, runtime_checkable


@dataclass(frozen=True)
class GenerationRequest:
    """A prompt to send to a language model, with an output limit."""
 
    prompt: str
    max_output_tokens: int = 256


@dataclass(frozen=True)
class GenerationResult:
    """Text produced by a language model and where it came from."""
 
    text: str
    simulated: bool
    model: str


@runtime_checkable
class LLMPort(Protocol):
    """Contract that every text-generation adapter must follow."""

    def generate(self, request: GenerationRequest) -> GenerationResult:
        """Generate text for the request and return the result."""
