from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "MailPilot"
    app_env: str = Field(default="development", alias="MAILPILOT_ENV")
    log_level: str = Field(default="INFO", alias="MAILPILOT_LOG_LEVEL")

    # LLM (Ollama) – wired in V0.2
    ollama_base_url: str = Field(default="http://localhost:11434", alias="OLLAMA_BASE_URL")
    ollama_model: str = Field(default="qwen3:8b", alias="OLLAMA_MODEL")

    # Mail (Microsoft Graph) – wired in V0.3
    graph_client_id: str = Field(default="", alias="GRAPH_CLIENT_ID")
    graph_client_secret: str = Field(default="", alias="GRAPH_CLIENT_SECRET")
    graph_tenant_id: str = Field(default="common", alias="GRAPH_TENANT_ID")
    graph_token_cache_path: str = Field(
        default=".mailpilot_msal_cache.json",
        alias="GRAPH_TOKEN_CACHE_PATH",
    )

    # Infrastructure – wired in Phase 2
    database_url: str = Field(
        default="sqlite:///./mailpilot.db",
        alias="DATABASE_URL",
    )
    redis_url: str = Field(default="redis://localhost:6379/0", alias="REDIS_URL")


@lru_cache
def get_settings() -> Settings:
    return Settings()
