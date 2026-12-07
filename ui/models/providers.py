"""Translate UI provider labels into configured chat clients."""

from llm.chat import ChatClient
from llm.factory import Provider, create_client


def build_client(provider: str) -> ChatClient:
    """Translate a UI provider label and build the corresponding client."""
    providers: dict[str, Provider] = {
        "Ollama (local)": "ollama",
        "OpenAI (cloud)": "openai",
    }
    return create_client(providers[provider])
