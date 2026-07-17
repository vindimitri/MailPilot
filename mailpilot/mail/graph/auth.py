"""Microsoft Graph authentication via MSAL (device code flow)."""

from __future__ import annotations

from pathlib import Path

from msal import PublicClientApplication, SerializableTokenCache

from mailpilot.core.exceptions import ConfigurationError, ProviderError

GRAPH_SCOPES = [
    "https://graph.microsoft.com/Mail.Read",
    "User.Read",
]


class GraphAuthenticator:
    """Acquires and caches OAuth2 tokens for Microsoft Graph."""

    def __init__(
        self,
        client_id: str,
        tenant_id: str = "common",
        cache_path: Path | None = None,
    ) -> None:
        self._client_id = client_id
        self._authority = f"https://login.microsoftonline.com/{tenant_id}"
        self._cache_path = cache_path or Path(".mailpilot_msal_cache.json")
        self._cache = SerializableTokenCache()

        if self._cache_path.exists():
            self._cache.deserialize(self._cache_path.read_text(encoding="utf-8"))

    def get_access_token(self) -> str:
        if not self._client_id:
            raise ConfigurationError(
                "GRAPH_CLIENT_ID is not set. Register an Azure app and add it to .env."
            )

        app = self._build_app()
        accounts = app.get_accounts()

        result = None
        if accounts:
            result = app.acquire_token_silent(GRAPH_SCOPES, account=accounts[0])

        if not result:
            result = self._authenticate_device_flow(app)

        self._persist_cache()

        if not result or "access_token" not in result:
            error = (result or {}).get("error_description", "Unknown authentication error.")
            raise ProviderError(f"Microsoft Graph authentication failed: {error}")

        return result["access_token"]

    def _build_app(self) -> PublicClientApplication:
        return PublicClientApplication(
            self._client_id,
            authority=self._authority,
            token_cache=self._cache,
        )

    def _authenticate_device_flow(self, app: PublicClientApplication) -> dict:
        flow = app.initiate_device_flow(scopes=GRAPH_SCOPES)
        if "user_code" not in flow:
            raise ProviderError(
                f"Failed to start device login: {flow.get('error_description', flow)}"
            )

        print("\n--- Microsoft Graph Login ---")
        print(flow["message"])
        print("-----------------------------\n")

        return app.acquire_token_by_device_flow(flow)

    def _persist_cache(self) -> None:
        if self._cache.has_state_changed:
            self._cache_path.write_text(self._cache.serialize(), encoding="utf-8")
