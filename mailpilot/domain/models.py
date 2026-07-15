from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from uuid import UUID, uuid4


class JobStatus(StrEnum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass(frozen=True)
class EmailMessage:
    message_id: str
    subject: str
    sender: str
    body: str
    received_at: datetime | None = None


@dataclass(frozen=True)
class Draft:
    subject: str
    body: str
    reply_to_message_id: str


@dataclass
class MailJob:
    id: UUID = field(default_factory=uuid4)
    message_id: str = ""
    status: JobStatus = JobStatus.PENDING
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
