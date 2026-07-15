import logging

from mailpilot.domain.models import JobStatus, MailJob
from mailpilot.llm.provider import LLMProvider
from mailpilot.mail.provider import MailProvider

logger = logging.getLogger(__name__)


class MailJobProcessor:
    """Processes mail jobs – full pipeline wired in V0.4+."""

    def __init__(self, mail: MailProvider, llm: LLMProvider) -> None:
        self._mail = mail
        self._llm = llm

    async def process(self, job: MailJob) -> MailJob:
        logger.info("Processing job %s (stub – V0.4)", job.id)
        job.status = JobStatus.PENDING
        return job
