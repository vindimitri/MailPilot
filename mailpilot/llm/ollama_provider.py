from mailpilot.llm.provider import LLMProvider


class OllamaProvider(LLMProvider):
    """Ollama LLM provider – implementation in V0.2."""

    def __init__(self, base_url: str, default_model: str) -> None:
        self._base_url = base_url.rstrip("/")
        self._default_model = default_model

    async def complete(self, prompt: str, *, model: str | None = None) -> str:
        raise NotImplementedError("OllamaProvider will be implemented in V0.2.")
