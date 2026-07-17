from pathlib import Path

from dataclasses import dataclass

from mailpilot.config.settings import Settings, get_settings
from mailpilot.llm.ollama_provider import OllamaProvider
from mailpilot.llm.provider import LLMProvider
from mailpilot.mail.graph_provider import GraphMailProvider
from mailpilot.mail.provider import MailProvider
from mailpilot.worker.processor import MailJobProcessor


@dataclass
class ServiceContainer:
    """Dependency injection container – wires providers from configuration."""

    settings: Settings
    mail: MailProvider
    llm: LLMProvider
    processor: MailJobProcessor


def build_container(settings: Settings | None = None) -> ServiceContainer:
    settings = settings or get_settings()

    mail = GraphMailProvider(
        client_id=settings.graph_client_id,
        tenant_id=settings.graph_tenant_id,
        cache_path=Path(settings.graph_token_cache_path),
    )
    llm = OllamaProvider(
        base_url=settings.ollama_base_url,
        default_model=settings.ollama_model,
    )
    processor = MailJobProcessor(mail=mail, llm=llm)

    return ServiceContainer(
        settings=settings,
        mail=mail,
        llm=llm,
        processor=processor,
    )
