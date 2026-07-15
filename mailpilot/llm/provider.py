from abc import ABC, abstractmethod


class LLMProvider(ABC):
    """Abstract interface for LLM backends (Ollama, vLLM, Azure OpenAI, …)."""

    @abstractmethod
    async def complete(self, prompt: str, *, model: str | None = None) -> str:
        """Send a prompt and return the generated text."""
