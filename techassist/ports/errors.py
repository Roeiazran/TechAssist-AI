"""Errors raised by providers and run-mode selection."""


class ProviderError(Exception):
    """Base class for all errors raised by a model provider."""


class QuotaExceeded(ProviderError):
    """The provider's usage quota or budget is used up."""


class ProviderUnavailable(ProviderError):
    """The provider cannot be reached or is not configured."""


class ModeNotImplemented(ProviderError):
    """The selected run mode exists but has no adapters yet."""
