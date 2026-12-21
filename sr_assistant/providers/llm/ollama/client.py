"""Adapt Ollama's chat endpoint to the common language-model contract."""

import json
from collections.abc import Sequence
from dataclasses import asdict
from http.client import HTTPException
from time import perf_counter
from typing import Literal
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from sr_assistant.providers.llm import errors
from sr_assistant.providers.llm.client import ChatMessage, ChatResponse
from sr_assistant.providers.llm.ollama.settings import OllamaSettings


class _OllamaMessage(BaseModel):
    """Validate final assistant text while ignoring unused provider fields."""

    model_config = ConfigDict(
        strict=True,
        str_strip_whitespace=True,
        extra="ignore",
    )

    role: Literal["assistant"]
    content: str = Field(min_length=1)


class _OllamaResponse(BaseModel):
    """Validate completion metadata before constructing a common response."""

    model_config = ConfigDict(
        strict=True,
        str_strip_whitespace=True,
        extra="ignore",
    )

    model: str = Field(min_length=1)
    message: _OllamaMessage
    done: bool
    done_reason: Literal["stop"] | None = None
    prompt_eval_count: int | None = Field(default=None, ge=0)
    eval_count: int | None = Field(default=None, ge=0)


class OllamaClient:
    """Send blocking text requests using validated Ollama settings."""

    def __init__(self, settings: OllamaSettings) -> None:
        """Receive the configuration supplied by dependency composition."""
        self._settings = settings

    def chat(self, messages: Sequence[ChatMessage]) -> ChatResponse:
        """Return final text and metadata or raise a common provider error.

        Require at least one message. Accept a response only when done is
        true and its completion reason is stop, absent, or null. Report
        malformed or truncated responses through ResponseError.
        """
        if not messages:
            raise ValueError("messages must not be empty.")

        options = {"num_ctx": self._settings.context_tokens}
        if self._settings.max_output_tokens is not None:
            options["num_predict"] = self._settings.max_output_tokens

        payload = {
            "model": self._settings.model,
            "messages": [asdict(message) for message in messages],
            "stream": False,
            "options": options,
        }
        if self._settings.request_thinking is not None:
            payload["think"] = self._settings.request_thinking

        base_url = str(self._settings.base_url).rstrip("/")
        request = Request(
            f"{base_url}/api/chat",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        started_at = perf_counter()
        try:
            with urlopen(
                request,
                timeout=self._settings.timeout_seconds,
            ) as response:
                body = response.read()
        except HTTPError as error:
            error.close()
            raise errors.RequestError(
                f"Ollama rejected the request with HTTP status {error.code}."
            ) from error
        except (URLError, OSError) as error:
            raise errors.ConnectionError(
                "Could not connect to Ollama or the request timed out."
            ) from error
        except HTTPException as error:
            raise errors.ResponseError(
                "Ollama returned an incomplete or invalid HTTP response."
            ) from error

        latency_seconds = perf_counter() - started_at

        try:
            result = _OllamaResponse.model_validate_json(body)
        except ValidationError as error:
            raise errors.ResponseError(
                "Ollama returned an invalid or unusable chat response."
            ) from error

        if not result.done:
            raise errors.ResponseError("Ollama returned an incomplete response.")

        return ChatResponse(
            content=result.message.content,
            provider="Ollama",
            model=result.model,
            latency_seconds=latency_seconds,
            input_tokens=result.prompt_eval_count,
            output_tokens=result.eval_count,
        )
    