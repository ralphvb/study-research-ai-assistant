"""Verify OpenAI requests and response conversion without calling the API."""

from unittest.mock import MagicMock, Mock

import pytest
from openai import (
    APIConnectionError,
    APIResponseValidationError,
    APIStatusError,
    APITimeoutError,
)
from openai.types.responses import Response

from sr_assistant.providers.llm import errors
from sr_assistant.providers.llm.client import ChatMessage, ChatResponse
from sr_assistant.providers.llm.openai import client as client_module
from sr_assistant.providers.llm.openai.client import OpenAIClient
from sr_assistant.providers.llm.openai.settings import OpenAISettings


def _message(
    *texts: object,
    status: str = "completed",
    role: str = "assistant",
) -> dict[str, object]:
    """Build SDK-shaped message data for valid and invalid test cases."""
    return {
        "id": "msg_test",
        "type": "message",
        "role": role,
        "status": status,
        "content": [
            {"type": "output_text", "text": text, "annotations": []} for text in texts
        ],
    }


@pytest.fixture
def settings() -> OpenAISettings:
    """Provide explicit settings using a credential with no API access."""
    return OpenAISettings(
        _env_file=None,
        api_key="test-only-credential",
        model="requested-model",
        timeout_seconds=30.0,
    )


@pytest.fixture
def response_data() -> dict[str, object]:
    """Provide a valid SDK response with reasoning and ordered text fragments."""
    return {
        "id": "resp_test",
        "created_at": 0,
        "model": "served-model",
        "object": "response",
        "status": "completed",
        "parallel_tool_calls": False,
        "tool_choice": "auto",
        "tools": [],
        "output": [
            {"id": "rs_test", "type": "reasoning", "summary": []},
            _message("  Final ", "answer.  "),
        ],
        "usage": {
            "input_tokens": 12,
            "input_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 0},
            "output_tokens": 7,
            "output_tokens_details": {"reasoning_tokens": 0},
            "total_tokens": 19,
        },
    }


@pytest.fixture
def sdk_factory(monkeypatch: pytest.MonkeyPatch) -> MagicMock:
    """Replace SDK session construction at the client module boundary."""
    factory = MagicMock()
    monkeypatch.setattr(client_module, "OpenAI", factory)
    return factory


@pytest.fixture
def sdk(
    sdk_factory: MagicMock,
    response_data: dict[str, object],
) -> MagicMock:
    """Return the simulated session with a response validated by SDK models."""
    session = sdk_factory.return_value.__enter__.return_value
    session.responses.create.return_value = Response.model_validate(response_data)
    return session


def test_returns_final_text_and_observed_metadata(
    settings: OpenAISettings,
    sdk: MagicMock,
    sdk_factory: MagicMock,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Preserve fragment spacing and return model, usage, and elapsed time."""
    monkeypatch.setattr(
        client_module,
        "perf_counter",
        Mock(side_effect=[10.0, 10.25]),
    )

    result = OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])

    assert isinstance(result, ChatResponse)
    assert result.content == "Final answer."
    assert result.provider == "OpenAI"
    assert result.model == "served-model"
    assert result.latency_seconds == 0.25
    assert result.input_tokens == 12
    assert result.output_tokens == 7
    sdk.responses.create.assert_called_once()
    sdk_factory.return_value.__exit__.assert_called_once()


def test_sends_ordered_messages_with_explicit_request_policy(
    settings: OpenAISettings,
    sdk: MagicMock,
    sdk_factory: MagicMock,
) -> None:
    """Construct one bounded session and submit the complete ordered history."""
    client = OpenAIClient(settings)
    sdk_factory.assert_not_called()
    messages = (
        ChatMessage("system", "Explain concepts."),
        ChatMessage("user", "Comparar teorías."),
        ChatMessage("assistant", "Which theories?"),
        ChatMessage("user", "Two organizational theories."),
    )

    client.chat(messages)

    sdk_factory.assert_called_once_with(
        api_key="test-only-credential",
        timeout=30.0,
        max_retries=0,
    )
    sdk.responses.create.assert_called_once_with(
        model="requested-model",
        input=[
            {"role": "system", "content": "Explain concepts."},
            {"role": "user", "content": "Comparar teorías."},
            {"role": "assistant", "content": "Which theories?"},
            {"role": "user", "content": "Two organizational theories."},
        ],
        store=False,
        stream=False,
    )


@pytest.mark.parametrize(
    "status",
    ["incomplete", "failed", "in_progress", "cancelled", "queued", None],
)
def test_rejects_unfinished_responses(
    settings: OpenAISettings,
    sdk: MagicMock,
    response_data: dict[str, object],
    status: object,
) -> None:
    """Require a completed response even when text is present."""
    response_data["status"] = status
    sdk.responses.create.return_value = Response.model_construct(**response_data)

    with pytest.raises(errors.ResponseError):
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])


@pytest.mark.parametrize("model", ["", "   ", 42, None])
def test_requires_a_reported_model(
    settings: OpenAISettings,
    sdk: MagicMock,
    response_data: dict[str, object],
    model: object,
) -> None:
    """Require a usable identifier for the model that served the request."""
    response_data["model"] = model
    sdk.responses.create.return_value = Response.model_construct(**response_data)

    with pytest.raises(errors.ResponseError):
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])


@pytest.mark.parametrize("field_name", ["error", "incomplete_details"])
def test_rejects_inconsistent_completion_evidence(
    settings: OpenAISettings,
    sdk: MagicMock,
    response_data: dict[str, object],
    field_name: str,
) -> None:
    """Reject error or incomplete metadata accompanying a completed status."""
    response_data[field_name] = {"reason": "Not a complete result."}
    sdk.responses.create.return_value = Response.model_construct(**response_data)

    with pytest.raises(errors.ResponseError):
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])


@pytest.mark.parametrize(
    "output",
    [
        [],
        [{"id": "rs_test", "type": "reasoning", "summary": []}],
        [_message()],
        [_message(" \n\t")],
        [{**_message(), "content": [{"type": "refusal", "refusal": "Declined."}]}],
        [{"type": "function_call", "name": "example_tool"}],
        [_message("Partial text."), {"type": "function_call", "name": "example_tool"}],
        [_message("Partial text.", status="incomplete")],
        [_message("Wrong role.", role="user")],
        [_message(42)],
        None,
        "not an output list",
    ],
)
def test_rejects_empty_or_unsupported_output(
    settings: OpenAISettings,
    sdk: MagicMock,
    response_data: dict[str, object],
    output: object,
) -> None:
    """Reject missing text, refusals, tool requests, and incomplete messages."""
    response_data["output"] = output
    sdk.responses.create.return_value = Response.model_construct(**response_data)

    with pytest.raises(errors.ResponseError):
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])


@pytest.mark.parametrize("field_name", ["input_tokens", "output_tokens"])
@pytest.mark.parametrize("value", [-1, True, "12", 1.5])
def test_rejects_invalid_token_counts(
    settings: OpenAISettings,
    sdk: MagicMock,
    response_data: dict[str, object],
    field_name: str,
    value: object,
) -> None:
    """Require reported counts to contain nonnegative integers or null."""
    response_data["usage"] = {field_name: value}
    sdk.responses.create.return_value = Response.model_construct(**response_data)

    with pytest.raises(errors.ResponseError):
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])


@pytest.mark.parametrize(
    ("usage", "expected"),
    [(None, None), ({}, None), ({"input_tokens": 0, "output_tokens": 0}, 0)],
)
def test_preserves_optional_usage_information(
    settings: OpenAISettings,
    sdk: MagicMock,
    response_data: dict[str, object],
    usage: object,
    expected: int | None,
) -> None:
    """Keep absent counts unknown and preserve reported zero values."""
    response_data["usage"] = usage
    sdk.responses.create.return_value = Response.model_construct(**response_data)

    result = OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])

    assert result.input_tokens == expected
    assert result.output_tokens == expected


@pytest.mark.parametrize("response", [None, "not a response", []])
def test_reports_invalid_sdk_results(
    settings: OpenAISettings,
    sdk: MagicMock,
    response: object,
) -> None:
    """Translate incompatible SDK results into the common response error."""
    sdk.responses.create.return_value = response

    with pytest.raises(errors.ResponseError) as caught:
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])

    assert caught.value.__cause__ is not None


@pytest.mark.parametrize("error_type", [APIConnectionError, APITimeoutError])
def test_translates_connection_failures(
    settings: OpenAISettings,
    sdk: MagicMock,
    sdk_factory: MagicMock,
    error_type: type[APIConnectionError],
) -> None:
    """Translate SDK connection and timeout failures and close the session."""
    original = error_type(request=Mock())
    sdk.responses.create.side_effect = original

    with pytest.raises(errors.ConnectionError) as caught:
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])

    assert caught.value.__cause__ is original
    sdk.responses.create.assert_called_once()
    sdk_factory.return_value.__exit__.assert_called_once()


@pytest.mark.parametrize("status", [400, 401, 429, 500])
def test_translates_http_rejections(
    settings: OpenAISettings,
    sdk: MagicMock,
    sdk_factory: MagicMock,
    status: int,
) -> None:
    """Expose SDK HTTP failures without including provider response bodies."""
    response = Mock(status_code=status, request=Mock(), headers={})
    original = APIStatusError("Rejected", response=response, body=None)
    sdk.responses.create.side_effect = original

    with pytest.raises(errors.RequestError, match=str(status)) as caught:
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])

    assert caught.value.__cause__ is original
    sdk.responses.create.assert_called_once()
    sdk_factory.return_value.__exit__.assert_called_once()


def test_translates_sdk_response_validation_failures(
    settings: OpenAISettings,
    sdk: MagicMock,
) -> None:
    """Translate the SDK's own response-validation exception."""
    original = APIResponseValidationError(
        response=Mock(status_code=200, request=Mock()),
        body=None,
    )
    sdk.responses.create.side_effect = original

    with pytest.raises(errors.ResponseError) as caught:
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])

    assert caught.value.__cause__ is original


def test_rejects_empty_conversations_before_sdk_construction(
    settings: OpenAISettings,
    sdk_factory: MagicMock,
) -> None:
    """Require messages before allocating a session or requesting generation."""
    with pytest.raises(ValueError, match="messages"):
        OpenAIClient(settings).chat([])

    sdk_factory.assert_not_called()


def test_preserves_unexpected_programming_errors(
    settings: OpenAISettings,
    sdk: MagicMock,
    sdk_factory: MagicMock,
) -> None:
    """Allow unexpected defects to surface while closing the SDK session."""
    sdk.responses.create.side_effect = RuntimeError("Unexpected defect")

    with pytest.raises(RuntimeError, match="Unexpected defect"):
        OpenAIClient(settings).chat([ChatMessage("user", "Explain.")])

    sdk_factory.return_value.__exit__.assert_called_once()
