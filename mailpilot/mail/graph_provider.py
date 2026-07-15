from mailpilot.domain.models import Draft, EmailMessage
from mailpilot.mail.provider import MailProvider


class GraphMailProvider(MailProvider):
    """Microsoft Graph API mail provider – implementation in V0.3."""

    async def get_message(self, message_id: str) -> EmailMessage:
        raise NotImplementedError("GraphMailProvider will be implemented in V0.3.")

    async def list_inbox_messages(self, *, limit: int = 10) -> list[EmailMessage]:
        raise NotImplementedError("GraphMailProvider will be implemented in V0.3.")

    async def save_draft(self, draft: Draft) -> str:
        raise NotImplementedError("GraphMailProvider will be implemented in V0.5.")
