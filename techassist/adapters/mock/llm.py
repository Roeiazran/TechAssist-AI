"""Mock LLM adapter: deterministic, simulated answers without a real model."""
from techassist.ports.llm import GenerationRequest, GenerationResult


class MockLLM:
    """Fake language model that echoes the prompt, labelled as simulated."""

    def generate(self, request: GenerationRequest) -> GenerationResult:
        """Return a simulated answer built from the prompt."""
        return GenerationResult(
            text=f"[SIMULATED] {request.prompt}",
            simulated=True,
            model="mock",
        )
