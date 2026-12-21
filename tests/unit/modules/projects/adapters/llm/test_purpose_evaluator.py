"""Verify purpose response translation without contacting a model provider."""

import json
from collections.abc import Sequence

import pytest

from sr_assistant.modules.projects.adapters.llm.purpose_evaluator import (
    LLMPurposeEvaluator,
)
from sr_assistant.modules.projects.contracts import PurposeEvaluationError
from sr_assistant.modules.projects.purpose_evaluation import PurposeStatus
from sr_assistant.providers.llm import errors
from sr_assistant.providers.llm.client import ChatMessage, ChatResponse


class StubClient:
    """Return controlled content or raise a supplied provider error."""

    def __init__(
        self,
        content: str = "",
        error: Exception | None = None,
    ) -> None:
        """Retain the configured response and record incoming requests."""
        self.content = content
        self.error = error
        self.calls: list[list[ChatMessage]] = []

    def chat(self, messages: Sequence[ChatMessage]) -> ChatResponse:
        """Record a request and produce the configured outcome."""
        self.calls.append(list(messages))

        if self.error is not None:
            raise self.error

        return ChatResponse(
            content=self.content,
            provider="stub",
            model="stub",
            latency_seconds=0.0,
        )


@pytest.mark.parametrize("status", list(PurposeStatus))
def test_translates_supported_assessments(status: PurposeStatus) -> None:
    """Convert every supported provider status into the application enum."""
    client = StubClient(
        json.dumps({"status": status.value, "reason": " Details."})
    )

    result = LLMPurposeEvaluator(client).evaluate("Compare two theories.")

    assert result.status is status
    assert result.reason == "Details."


def test_sends_instructions_and_normalized_purpose() -> None:
    """Send one request with system instructions and a separate JSON purpose."""
    client = StubClient(
        '{"status":"academic","reason":"A learning objective."}'
    )

    LLMPurposeEvaluator(client).evaluate(
        "  Comparar teorías organizacionales. \n"
    )

    assert len(client.calls) == 1

    messages = client.calls[0]

    assert [message.role for message in messages] == ["system", "user"]
    assert messages[0].content.strip()
    assert json.loads(messages[1].content) == {
        "purpose": "Comparar teorías organizacionales.",
    }


@pytest.mark.parametrize(
    "content",
    [
        "",
        "not JSON",
        "null",
        "[]",
        '{"status":"unknown","reason":"Details."}',
        '{"status":"academic"}',
        '{"status":"academic","reason":"   "}',
        '{"status":"academic","reason":42}',
        '{"status":"academic","reason":"Details.","extra":true}',
        '```json\n{"status":"academic","reason":"Details."}\n```',
    ],
)
def test_reports_invalid_provider_responses(content: str) -> None:
    """Report malformed or incompatible responses as evaluation failures."""
    client = StubClient(content)

    with pytest.raises(
        PurposeEvaluationError,
        match="invalid purpose assessment",
    ):
        LLMPurposeEvaluator(client).evaluate("Compare two theories.")


@pytest.mark.parametrize(
    "error_type",
    [
        errors.ConfigurationError,
        errors.ConnectionError,
        errors.RequestError,
        errors.ResponseError,
    ],
)
def test_translates_provider_errors(
    error_type: type[errors.LLMError],
) -> None:
    """Expose provider failures through the application exception contract."""
    original = error_type("Provider failure.")
    client = StubClient(error=original)

    with pytest.raises(PurposeEvaluationError) as caught:
        LLMPurposeEvaluator(client).evaluate("Study a theory.")

    assert caught.value.__cause__ is original


@pytest.mark.parametrize("purpose", ["", "   ", "\n\t"])
def test_rejects_blank_purpose_before_calling_client(
    purpose: str,
) -> None:
    """Prevent model requests when the supplied purpose is blank."""
    client = StubClient()

    with pytest.raises(ValueError, match="purpose"):
        LLMPurposeEvaluator(client).evaluate(purpose)

    assert client.calls == []


@pytest.mark.parametrize("purpose", [None, 42])
def test_rejects_non_string_purpose(purpose: object) -> None:
    """Reject incorrect input types before requesting model evaluation."""
    client = StubClient()

    with pytest.raises(TypeError, match="purpose"):
        LLMPurposeEvaluator(client).evaluate(purpose)

    assert client.calls == []


def test_preserves_unexpected_programming_errors() -> None:
    """Allow unexpected client defects to surface for diagnosis."""
    client = StubClient(error=RuntimeError("Unexpected defect"))

    with pytest.raises(RuntimeError, match="Unexpected defect"):
        LLMPurposeEvaluator(client).evaluate("Study a theory.")