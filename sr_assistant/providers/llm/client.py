"""Define common messages, responses, and the language-model client contract."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal, Protocol


@dataclass(frozen=True)
class ChatMessage:
    """Represent one message sent to a language-model provider."""

    role: Literal["system", "user", "assistant"]
    content: str


@dataclass(frozen=True)
class ChatResponse:
    """Hold generated content and the provider metadata for one request."""

    content: str
    provider: str
    model: str
    latency_seconds: float
    input_tokens: int | None = None
    output_tokens: int | None = None


class ChatClient(Protocol):
    """Describe the capability required by model-assisted adapters."""

    def chat(self, messages: Sequence[ChatMessage]) -> ChatResponse:
        """Generate a reply to the supplied messages."""