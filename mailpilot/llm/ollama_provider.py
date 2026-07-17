import httpx

from mailpilot.core.exceptions import ProviderError
from mailpilot.llm.provider import LLMProvider


class OllamaProvider(LLMProvider):
    """LLM provider that communicates exclusively with a local Ollama instance."""

    def __init__(
        self,
        base_url: str,
        default_model: str,
        *,
        timeout: float = 120.0,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._default_model = default_model
        self._timeout = timeout

    async def complete(self, prompt: str, *, model: str | None = None) -> str:
        model_name = model or self._default_model

        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self._base_url}/api/generate",
                    json={
                        "model": model_name,
                        "prompt": prompt,
                        "stream": False,
                    },
                    timeout=self._timeout,
                )
        except httpx.HTTPError as exc:
            raise ProviderError(f"Failed to reach Ollama at {self._base_url}: {exc}") from exc

        if not response.is_success:
            try:
                detail = response.json().get("error", response.text)
            except ValueError:
                detail = response.text
            raise ProviderError(f"Ollama request failed ({response.status_code}): {detail}")

        data = response.json()
        text = data.get("response")
        if not isinstance(text, str):
            raise ProviderError("Ollama response did not contain a text response.")

        return text
