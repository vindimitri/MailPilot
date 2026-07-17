from unittest.mock import AsyncMock, patch

import httpx
import pytest

from mailpilot.core.exceptions import ProviderError
from mailpilot.llm.ollama_provider import OllamaProvider


@pytest.mark.asyncio
async def test_complete_returns_response_text() -> None:
    provider = OllamaProvider("http://localhost:11434", "qwen3:8b")
    mock_response = httpx.Response(
        200,
        json={"response": "MailPilot ist ein E-Mail-Assistent."},
        request=httpx.Request("POST", "http://localhost:11434/api/generate"),
    )

    with patch("httpx.AsyncClient.post", new_callable=AsyncMock, return_value=mock_response):
        result = await provider.complete("Was ist MailPilot?")

    assert result == "MailPilot ist ein E-Mail-Assistent."


@pytest.mark.asyncio
async def test_complete_raises_on_ollama_error() -> None:
    provider = OllamaProvider("http://localhost:11434", "qwen3:8b")
    mock_response = httpx.Response(
        500,
        json={"error": "model not found"},
        request=httpx.Request("POST", "http://localhost:11434/api/generate"),
    )

    with patch("httpx.AsyncClient.post", new_callable=AsyncMock, return_value=mock_response):
        with pytest.raises(ProviderError, match="Ollama request failed"):
            await provider.complete("test")
