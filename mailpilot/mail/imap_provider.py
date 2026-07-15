from mailpilot.core.exceptions import ProviderError
from mailpilot.domain.models import Draft, EmailMessage
from mailpilot.mail.provider import MailProvider


class ImapMailProvider(MailProvider):
    """Optional IMAP fallback – not required for the primary flow."""

    async def get_message(self, message_id: str) -> EmailMessage:
        raise NotImplementedError("ImapMailProvider is optional and not yet implemented.")

    async def list_inbox_messages(self, *, limit: int = 10) -> list[EmailMessage]:
        raise NotImplementedError("ImapMailProvider is optional and not yet implemented.")

    async def save_draft(self, draft: Draft) -> str:
        raise ProviderError("IMAP does not support saving Outlook drafts.")
