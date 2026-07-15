from abc import ABC, abstractmethod
from uuid import UUID

from mailpilot.domain.models import MailJob


class JobQueue(ABC):
    """Abstract job queue (Redis in production)."""

    @abstractmethod
    async def enqueue(self, job: MailJob) -> UUID:
        """Add a job to the queue."""

    @abstractmethod
    async def dequeue(self) -> MailJob | None:
        """Take the next pending job, or None if empty."""
