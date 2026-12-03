"""Build chat clients using the selected provider's configuration."""

from typing import Literal

from pydantic import ValidationError

from llm import errors as llm_errors
from llm.chat import ChatClient
from llm.ollama.client import OllamaClient
from llm.ollama.settings import OllamaSettings
from llm.openai.client import OpenAIClient
from llm.openai.settings import OpenAISettings

Provider = Literal["ollama", "openai"]


def create_client(provider: Provider) -> ChatClient:
    """Build a client after loading only its provider's settings."""

    try:
        if provider == "ollama":
            return OllamaClient(OllamaSettings())

        if provider == "openai":
            return OpenAIClient(OpenAISettings())
    except ValidationError as error:
        raise llm_errors.ConfigurationError(
            f"Missing or invalid configuration for {provider}"
        ) from error

    raise llm_errors.ConfigurationError(f"Unsupported provider: {provider}")
