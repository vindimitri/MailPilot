from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from mailpilot.mail.graph.client import GraphClient
from mailpilot.mail.graph_provider import GraphMailProvider


@pytest.mark.asyncio
async def test_list_inbox_messages_parses_graph_response() -> None:
    authenticator = MagicMock()
    authenticator.get_access_token.return_value = "test-token"

    client = GraphClient(authenticator)
    graph_payload = {
        "value": [
            {
                "id": "msg-1",
                "subject": "Hello",
                "from": {"emailAddress": {"address": "sender@example.com"}},
                "receivedDateTime": "2026-07-15T10:00:00Z",
                "bodyPreview": "Preview text",
            }
        ]
    }

    with patch.object(client, "_get", new_callable=AsyncMock, return_value=graph_payload):
        messages = await client.list_inbox_messages(limit=1)

    assert len(messages) == 1
    assert messages[0].message_id == "msg-1"
    assert messages[0].subject == "Hello"
    assert messages[0].sender == "sender@example.com"
    assert messages[0].body == "Preview text"


@pytest.mark.asyncio
async def test_graph_mail_provider_delegates_to_client() -> None:
    provider = GraphMailProvider(client_id="test-client-id")
    mock_messages = []

    with patch.object(provider._client, "list_inbox_messages", new_callable=AsyncMock, return_value=mock_messages):
        result = await provider.list_inbox_messages(limit=3)

    assert result == mock_messages
