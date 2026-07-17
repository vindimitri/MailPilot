"""Integration test: send a prompt to Qwen3 via Ollama and print the response."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mailpilot.services.container import build_container


async def main() -> None:
    container = build_container()
    prompt = "Antworte in einem kurzen Satz: Was ist MailPilot?"

    print(f"Modell: {container.settings.ollama_model}")
    print(f"Prompt: {prompt}\n")
    print("Antwort:")
    response = await container.llm.complete(prompt)
    print(response)


if __name__ == "__main__":
    asyncio.run(main())
