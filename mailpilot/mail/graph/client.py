"""HTTP client for Microsoft Graph mail endpoints."""

from __future__ import annotations

from datetime import UTC, datetime

import httpx

from mailpilot.core.exceptions import ProviderError
from mailpilot.domain.models import EmailMessage
from mailpilot.mail.graph.auth import GraphAuthenticator

GRAPH_BASE_URL = "https://graph.microsoft.com/v1.0"


class GraphClient:
    """Low-level Graph API client for mail operations."""

    def __init__(self, authenticator: GraphAuthenticator) -> None:
        self._authenticator = authenticator

    async def list_inbox_messages(self, *, limit: int = 10) -> list[EmailMessage]:
        params = {
            "$top": str(limit),
            "$orderby": "receivedDateTime desc",
            "$select": "id,subject,from,receivedDateTime,bodyPreview",
        }
        data = await self._get("/me/mailFolders/inbox/messages", params=params)
        return [self._parse_message(item, body=item.get("bodyPreview", "")) for item in data.get("value", [])]

    async def get_message(self, message_id: str) -> EmailMessage:
        params = {"$select": "id,subject,from,receivedDateTime,body"}
        data = await self._get(f"/me/messages/{message_id}", params=params)
        body_obj = data.get("body") or {}
        body = body_obj.get("content", "") if isinstance(body_obj, dict) else str(body_obj)
        return self._parse_message(data, body=body)

    async def _get(self, path: str, *, params: dict[str, str] | None = None) -> dict:
        token = self._authenticator.get_access_token()
        headers = {"Authorization": f"Bearer {token}"}

        try:
            async with httpx.AsyncClient(base_url=GRAPH_BASE_URL, timeout=30.0) as client:
                response = await client.get(path, headers=headers, params=params)
        except httpx.HTTPError as exc:
            raise ProviderError(f"Graph API request failed: {exc}") from exc

        if not response.is_success:
            detail = response.text
            try:
                detail = response.json().get("error", {}).get("message", detail)
            except ValueError:
                pass
            raise ProviderError(f"Graph API error ({response.status_code}): {detail}")

        return response.json()

    def _parse_message(self, item: dict, *, body: str) -> EmailMessage:
        sender = ""
        from_obj = item.get("from") or {}
        if isinstance(from_obj, dict):
            email_address = from_obj.get("emailAddress") or {}
            if isinstance(email_address, dict):
                sender = email_address.get("address") or email_address.get("name") or ""

        received_at = None
        received_raw = item.get("receivedDateTime")
        if isinstance(received_raw, str):
            received_at = datetime.fromisoformat(received_raw.replace("Z", "+00:00")).astimezone(UTC)

        return EmailMessage(
            message_id=item.get("id", ""),
            subject=item.get("subject") or "",
            sender=sender,
            body=(body or "").strip(),
            received_at=received_at,
        )
