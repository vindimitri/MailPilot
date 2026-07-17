from pathlib import Path

from mailpilot.domain.models import Draft, EmailMessage
from mailpilot.mail.graph.auth import GraphAuthenticator
from mailpilot.mail.graph.client import GraphClient
from mailpilot.mail.provider import MailProvider


class GraphMailProvider(MailProvider):
    """Microsoft Graph API mail provider."""

    def __init__(
        self,
        client_id: str,
        tenant_id: str = "common",
        *,
        cache_path: Path | None = None,
    ) -> None:
        authenticator = GraphAuthenticator(
            client_id=client_id,
            tenant_id=tenant_id,
            cache_path=cache_path,
        )
        self._client = GraphClient(authenticator)

    async def get_message(self, message_id: str) -> EmailMessage:
        return await self._client.get_message(message_id)

    async def list_inbox_messages(self, *, limit: int = 10) -> list[EmailMessage]:
        return await self._client.list_inbox_messages(limit=limit)

    async def save_draft(self, draft: Draft) -> str:
        raise NotImplementedError("GraphMailProvider.save_draft will be implemented in V0.5.")
