"""Construct the selected language-model client and its configuration."""

from typing import Literal

from pydantic import ValidationError

from sr_assistant.providers.llm.client import ChatClient
from sr_assistant.providers.llm.errors import ConfigurationError
from sr_assistant.providers.llm.ollama.client import OllamaClient
from sr_assistant.providers.llm.ollama.settings import OllamaSettings
from sr_assistant.providers.llm.openai.client import OpenAIClient
from sr_assistant.providers.llm.openai.settings import OpenAISettings

Provider = Literal["ollama", "openai"]


def create_client(provider: Provider) -> ChatClient:
    """Build a fresh client using only the selected provider's settings.

    Raise ConfigurationError for unsupported providers or invalid settings.
    Construction does not test connectivity or submit model requests.
    """
    try:
        if provider == "ollama":
            return OllamaClient(OllamaSettings())

        if provider == "openai":
            return OpenAIClient(OpenAISettings())
    except ValidationError as error:
        raise ConfigurationError(
            f"Missing or invalid configuration for {provider}."
        ) from error

    raise ConfigurationError("Unsupported model provider. Choose 'ollama' or 'openai'.")
