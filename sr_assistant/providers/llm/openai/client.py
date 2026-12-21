"""Adapt the OpenAI Responses API to the common language-model contract."""

from collections.abc import Sequence
from dataclasses import asdict
from time import perf_counter
from typing import Literal

from openai import (
    APIConnectionError,
    APIResponseValidationError,
    APIStatusError,
    OpenAI,
)
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from sr_assistant.providers.llm import errors
from sr_assistant.providers.llm.client import ChatMessage, ChatResponse
from sr_assistant.providers.llm.openai.settings import OpenAISettings


class _ResponseData(BaseModel):
    """Read relevant fields from SDK objects without coercing their types."""

    model_config = ConfigDict(
        strict=True,
        extra="ignore",
        from_attributes=True,
    )


class _OutputText(_ResponseData):
    """Preserve the exact text of one output fragment."""

    type: Literal["output_text"]
    text: str


class _AssistantMessage(_ResponseData):
    """Require completed assistant messages containing only text blocks."""

    type: Literal["message"]
    role: Literal["assistant"]
    status: Literal["completed"]
    content: list[_OutputText]


class _ReasoningItem(_ResponseData):
    """Recognize reasoning metadata without exposing it as final content."""

    type: Literal["reasoning"]


class _TokenUsage(_ResponseData):
    """Retain optional nonnegative token counts reported by the provider."""

    input_tokens: int | None = Field(default=None, ge=0)
    output_tokens: int | None = Field(default=None, ge=0)


class _OpenAIResponse(_ResponseData):
    """Validate completion evidence before producing a common response."""

    status: Literal["completed"]
    model: str
    output: list[_AssistantMessage | _ReasoningItem]
    usage: _TokenUsage | None = None
    error: None = None
    incomplete_details: None = None


class OpenAIClient:
    """Send blocking text requests using validated OpenAI settings."""

    def __init__(self, settings: OpenAISettings) -> None:
        """Receive configuration without opening an SDK session."""
        self._settings = settings

    def chat(self, messages: Sequence[ChatMessage]) -> ChatResponse:
        """Return complete text and metadata or raise a common provider error.

        Require at least one message. Open and close one SDK session per
        request. Disable automatic retries and reject output that requires
        capabilities outside the current text-response contract.
        """
        if not messages:
            raise ValueError("messages must not be empty.")

        input_messages = [asdict(message) for message in messages]

        started_at = perf_counter()
        try:
            with OpenAI(
                api_key=self._settings.api_key.get_secret_value(),
                timeout=self._settings.timeout_seconds,
                max_retries=0,
            ) as client:
                response = client.responses.create(
                    model=self._settings.model,
                    input=input_messages,
                    store=False,
                    stream=False,
                )
        except APIConnectionError as error:
            raise errors.ConnectionError(
                "Could not connect to OpenAI or the request timed out."
            ) from error
        except APIStatusError as error:
            raise errors.RequestError(
                f"OpenAI rejected the request with HTTP status {error.status_code}."
            ) from error
        except APIResponseValidationError as error:
            raise errors.ResponseError(
                "OpenAI returned data incompatible with the SDK response format."
            ) from error

        latency_seconds = perf_counter() - started_at

        try:
            result = _OpenAIResponse.model_validate(response)
        except ValidationError as error:
            raise errors.ResponseError(
                "OpenAI returned an invalid, incomplete, or unsupported response."
            ) from error

        content = "".join(
            part.text
            for item in result.output
            if isinstance(item, _AssistantMessage)
            for part in item.content
        ).strip()
        model = result.model.strip()

        if not content or not model:
            raise errors.ResponseError(
                "OpenAI returned an empty answer or an invalid model identifier."
            )

        return ChatResponse(
            content=content,
            provider="OpenAI",
            model=model,
            latency_seconds=latency_seconds,
            input_tokens=result.usage.input_tokens if result.usage else None,
            output_tokens=result.usage.output_tokens if result.usage else None,
        )
