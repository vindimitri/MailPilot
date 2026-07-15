from abc import ABC, abstractmethod
from uuid import UUID

from mailpilot.domain.models import MailJob


class MailJobRepository(ABC):
    """Persistence layer for mail jobs – PostgreSQL in Phase 2."""

    @abstractmethod
    async def save(self, job: MailJob) -> None:
        """Persist a mail job."""

    @abstractmethod
    async def get(self, job_id: UUID) -> MailJob | None:
        """Load a mail job by ID."""
