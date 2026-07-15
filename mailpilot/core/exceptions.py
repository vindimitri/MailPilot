class MailPilotError(Exception):
    """Base exception for all MailPilot errors."""


class ConfigurationError(MailPilotError):
    """Raised when required configuration is missing or invalid."""


class ProviderError(MailPilotError):
    """Raised when an external provider (mail, LLM) fails."""
