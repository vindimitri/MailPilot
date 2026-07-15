from abc import ABC, abstractmethod

from mailpilot.domain.models import Draft, EmailMessage


class MailProvider(ABC):
    """Abstract interface for mail backends (Graph, IMAP, …)."""

    @abstractmethod
    async def get_message(self, message_id: str) -> EmailMessage:
        """Fetch a single message by ID."""

    @abstractmethod
    async def list_inbox_messages(self, *, limit: int = 10) -> list[EmailMessage]:
        """Return recent inbox messages."""

    @abstractmethod
    async def save_draft(self, draft: Draft) -> str:
        """Persist a reply draft and return its ID."""
