"""Define provider-independent errors fro LLM configuration and requests."""


class LLMError(Exception):
    """Represent a failure when configuring or using an LLM client."""


class ConfigurationError(LLMError):
    """Indicate missing or invalid provider configuration."""


class ConnectionError(LLMError):
    """Indicate a connection failure or request timeout."""


class RequestError(LLMError):
    """Indicate that the provider rejected the request."""


class ResponseError(LLMError):
    """Indicate an incomplete or unusable provider response."""
