from datetime import UTC, datetime

from mailpilot.domain.models import EmailMessage, JobStatus, MailJob
from mailpilot.llm.provider import LLMProvider
from mailpilot.mail.provider import MailProvider
from mailpilot.services.container import build_container


def test_domain_models() -> None:
    msg = EmailMessage(
        message_id="abc",
        subject="Test",
        sender="a@example.com",
        body="Hello",
        received_at=datetime.now(UTC),
    )
    assert msg.subject == "Test"

    job = MailJob(message_id="abc")
    assert job.status == JobStatus.PENDING


def test_container_wires_providers() -> None:
    container = build_container()
    assert isinstance(container.mail, MailProvider)
    assert isinstance(container.llm, LLMProvider)


def test_health_endpoint() -> None:
    from fastapi.testclient import TestClient

    from mailpilot.main import app

    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
