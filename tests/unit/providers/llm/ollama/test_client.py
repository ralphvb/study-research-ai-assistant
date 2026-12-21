"""Verify Ollama requests and responses without contacting a server."""

import json
from http.client import IncompleteRead
from io import BytesIO
from unittest.mock import MagicMock, Mock
from urllib.error import HTTPError, URLError

import pytest

from sr_assistant.providers.llm import errors
from sr_assistant.providers.llm.client import ChatMessage, ChatResponse
from sr_assistant.providers.llm.ollama import client as client_module
from sr_assistant.providers.llm.ollama.client import OllamaClient
from sr_assistant.providers.llm.ollama.settings import OllamaSettings


@pytest.fixture
def settings() -> OllamaSettings:
    """Provide all settings explicitly to isolate machine configuration."""
    return OllamaSettings(
        _env_file=None,
        base_url="http://localhost:11434",
        model="requested-model:latest",
        context_tokens=8192,
        timeout_seconds=300.0,
        max_output_tokens=512,
        request_thinking=False,
    )


@pytest.fixture
def response_data() -> dict[str, object]:
    """Provide a completed response with final text and separate thinking."""
    return {
        "model": "served-model:latest",
        "message": {
            "role": "assistant",
            "content": "  Final answer.  ",
            "thinking": "Intermediate text outside the final answer.",
        },
        "done": True,
        "done_reason": "stop",
        "prompt_eval_count": 12,
        "eval_count": 7,
    }


@pytest.fixture
def urlopen_mock(
    monkeypatch: pytest.MonkeyPatch,
    response_data: dict[str, object],
) -> Mock:
    """Replace the HTTP boundary with an in-memory response."""
    transport = Mock(return_value=BytesIO(json.dumps(response_data).encode("utf-8")))
    monkeypatch.setattr(client_module, "urlopen", transport)
    return transport


def test_returns_final_text_and_observed_metadata(
    settings: OllamaSettings,
    urlopen_mock: Mock,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Return final content, reported model, usage, and measured latency."""
    monkeypatch.setattr(
        client_module,
        "perf_counter",
        Mock(side_effect=[10.0, 10.25]),
    )
    stream = urlopen_mock.return_value

    result = OllamaClient(settings).chat([ChatMessage("user", "Explain.")])

    assert isinstance(result, ChatResponse)
    assert result.content == "Final answer."
    assert result.provider == "Ollama"
    assert result.model == "served-model:latest"
    assert result.latency_seconds == 0.25
    assert result.input_tokens == 12
    assert result.output_tokens == 7
    assert stream.closed


def test_sends_ordered_messages_and_generation_settings(
    settings: OllamaSettings,
    urlopen_mock: Mock,
) -> None:
    """Send one JSON POST preserving conversation order and configuration."""
    messages = (
        ChatMessage("system", "Explain concepts."),
        ChatMessage("user", "Comparar teorías."),
        ChatMessage("assistant", "Which theories?"),
        ChatMessage("user", "Two organizational theories."),
    )

    OllamaClient(settings).chat(messages)

    urlopen_mock.assert_called_once()
    request = urlopen_mock.call_args.args[0]
    assert request.full_url == "http://localhost:11434/api/chat"
    assert request.get_method() == "POST"
    assert request.get_header("Content-type") == "application/json"
    assert urlopen_mock.call_args.kwargs == {"timeout": 300.0}
    assert json.loads(request.data) == {
        "model": "requested-model:latest",
        "messages": [
            {"role": "system", "content": "Explain concepts."},
            {"role": "user", "content": "Comparar teorías."},
            {"role": "assistant", "content": "Which theories?"},
            {"role": "user", "content": "Two organizational theories."},
        ],
        "stream": False,
        "options": {"num_ctx": 8192, "num_predict": 512},
        "think": False,
    }


@pytest.mark.parametrize("limit", [None, 512])
def test_sends_a_generation_cap_only_when_configured(
    settings: OllamaSettings,
    urlopen_mock: Mock,
    limit: int | None,
) -> None:
    """Leave provider generation defaults intact when no cap is supplied."""
    configured = settings.model_copy(update={"max_output_tokens": limit})

    OllamaClient(configured).chat([ChatMessage("user", "Explain.")])

    options = json.loads(urlopen_mock.call_args.args[0].data)["options"]
    if limit is None:
        assert "num_predict" not in options
    else:
        assert options["num_predict"] == limit


@pytest.mark.parametrize("thinking", [True, False, None])
def test_preserves_explicit_thinking_choices(
    settings: OllamaSettings,
    urlopen_mock: Mock,
    thinking: bool | None,
) -> None:
    """Forward both boolean choices and omit think for the model default."""
    configured = settings.model_copy(update={"request_thinking": thinking})

    OllamaClient(configured).chat([ChatMessage("user", "Explain.")])

    payload = json.loads(urlopen_mock.call_args.args[0].data)
    if thinking is None:
        assert "think" not in payload
    else:
        assert payload["think"] is thinking


def test_passes_an_explicit_unbounded_timeout(
    settings: OllamaSettings,
    urlopen_mock: Mock,
) -> None:
    """Pass None to the transport when the timeout is explicitly disabled."""
    configured = settings.model_copy(update={"timeout_seconds": None})

    OllamaClient(configured).chat([ChatMessage("user", "Explain.")])

    assert urlopen_mock.call_args.kwargs == {"timeout": None}


@pytest.mark.parametrize(
    ("usage", "expected"),
    [
        ({}, None),
        ({"prompt_eval_count": None, "eval_count": None}, None),
        ({"prompt_eval_count": 0, "eval_count": 0}, 0),
    ],
)
def test_preserves_optional_usage_information(
    settings: OllamaSettings,
    response_data: dict[str, object],
    urlopen_mock: Mock,
    usage: dict[str, object],
    expected: int | None,
) -> None:
    """Keep absent metrics unknown and preserve reported zero counts."""
    response_data.pop("prompt_eval_count")
    response_data.pop("eval_count")
    response_data.update(usage)
    urlopen_mock.return_value = BytesIO(json.dumps(response_data).encode())

    result = OllamaClient(settings).chat([ChatMessage("user", "Explain.")])

    assert result.input_tokens == expected
    assert result.output_tokens == expected


@pytest.mark.parametrize(
    "body",
    [
        b"",
        b"not JSON",
        b"null",
        b"[]",
        b"\xff",
        b"{}\n{}",
        b'{"error":"generation failed"}',
    ],
)
def test_reports_invalid_response_bodies(
    settings: OllamaSettings,
    urlopen_mock: Mock,
    body: bytes,
) -> None:
    """Reject malformed JSON, unexpected roots, and provider error bodies."""
    stream = BytesIO(body)
    urlopen_mock.return_value = stream

    with pytest.raises(errors.ResponseError) as caught:
        OllamaClient(settings).chat([ChatMessage("user", "Explain.")])

    assert caught.value.__cause__ is not None
    assert stream.closed


@pytest.mark.parametrize(
    "changes",
    [
        {"model": "   "},
        {"model": 42},
        {"message": None},
        {"message": {"role": "assistant", "content": ""}},
        {"message": {"role": "assistant", "content": " \n"}},
        {"message": {"role": "assistant", "content": 42}},
        {"message": {"role": "user", "content": "Wrong role."}},
        {"done": False},
        {"done": "true"},
        {"done": 1},
        {"done_reason": "length"},
        {"done_reason": "unexpected"},
    ],
)
def test_rejects_unusable_chat_responses(
    settings: OllamaSettings,
    response_data: dict[str, object],
    urlopen_mock: Mock,
    changes: dict[str, object],
) -> None:
    """Reject invalid types, empty answers, and unfinished generation."""
    response_data.update(changes)
    urlopen_mock.return_value = BytesIO(json.dumps(response_data).encode())

    with pytest.raises(errors.ResponseError):
        OllamaClient(settings).chat([ChatMessage("user", "Explain.")])


@pytest.mark.parametrize("field_name", ["model", "message", "done"])
def test_requires_response_evidence(
    settings: OllamaSettings,
    response_data: dict[str, object],
    urlopen_mock: Mock,
    field_name: str,
) -> None:
    """Require the model, assistant message, and completion indicator."""
    response_data.pop(field_name)
    urlopen_mock.return_value = BytesIO(json.dumps(response_data).encode())

    with pytest.raises(errors.ResponseError):
        OllamaClient(settings).chat([ChatMessage("user", "Explain.")])


@pytest.mark.parametrize("field_name", ["prompt_eval_count", "eval_count"])
@pytest.mark.parametrize("value", [-1, True, "12", 1.5])
def test_rejects_invalid_token_counts(
    settings: OllamaSettings,
    response_data: dict[str, object],
    urlopen_mock: Mock,
    field_name: str,
    value: object,
) -> None:
    """Require reported usage to contain nonnegative integers or null."""
    response_data[field_name] = value
    urlopen_mock.return_value = BytesIO(json.dumps(response_data).encode())

    with pytest.raises(errors.ResponseError):
        OllamaClient(settings).chat([ChatMessage("user", "Explain.")])


@pytest.mark.parametrize("include_null", [False, True])
def test_accepts_an_unspecified_completion_reason(
    settings: OllamaSettings,
    response_data: dict[str, object],
    urlopen_mock: Mock,
    include_null: bool,
) -> None:
    """Accept done responses when the server omits the optional reason."""
    response_data.pop("done_reason")
    if include_null:
        response_data["done_reason"] = None
    urlopen_mock.return_value = BytesIO(json.dumps(response_data).encode())

    result = OllamaClient(settings).chat([ChatMessage("user", "Explain.")])

    assert result.content == "Final answer."


@pytest.mark.parametrize("status", [400, 404, 429, 500])
def test_translates_http_rejections(
    settings: OllamaSettings,
    urlopen_mock: Mock,
    status: int,
) -> None:
    """Translate HTTP failures and release their response streams."""
    stream = BytesIO(b'{"error":"rejected"}')
    original = HTTPError(
        "http://localhost:11434/api/chat",
        status,
        "Rejected",
        None,
        stream,
    )
    urlopen_mock.side_effect = original

    with pytest.raises(errors.RequestError, match=str(status)) as caught:
        OllamaClient(settings).chat([ChatMessage("user", "Explain.")])

    assert caught.value.__cause__ is original
    assert stream.closed
    urlopen_mock.assert_called_once()


@pytest.mark.parametrize(
    "original",
    [URLError("Unavailable"), TimeoutError("Timed out"), OSError("Disconnected")],
)
def test_translates_connection_failures(
    settings: OllamaSettings,
    urlopen_mock: Mock,
    original: Exception,
) -> None:
    """Expose connection and timeout failures through the common contract."""
    urlopen_mock.side_effect = original

    with pytest.raises(errors.ConnectionError) as caught:
        OllamaClient(settings).chat([ChatMessage("user", "Explain.")])

    assert caught.value.__cause__ is original
    urlopen_mock.assert_called_once()


def test_reports_interrupted_response_reads(
    settings: OllamaSettings,
    urlopen_mock: Mock,
) -> None:
    """Report incomplete HTTP bodies and exit the response context."""
    original = IncompleteRead(b"partial", 10)
    response = MagicMock()
    response.__enter__.return_value.read.side_effect = original
    urlopen_mock.return_value = response

    with pytest.raises(errors.ResponseError) as caught:
        OllamaClient(settings).chat([ChatMessage("user", "Explain.")])

    assert caught.value.__cause__ is original
    response.__exit__.assert_called_once()


def test_rejects_empty_conversations_before_http(
    settings: OllamaSettings,
    urlopen_mock: Mock,
) -> None:
    """Require messages before attempting model generation."""
    with pytest.raises(ValueError, match="messages"):
        OllamaClient(settings).chat([])

    urlopen_mock.assert_not_called()


def test_preserves_unexpected_programming_errors(
    settings: OllamaSettings,
    urlopen_mock: Mock,
) -> None:
    """Allow unexpected defects to surface instead of reclassifying them."""
    urlopen_mock.side_effect = RuntimeError("Unexpected defect")

    with pytest.raises(RuntimeError, match="Unexpected defect"):
        OllamaClient(settings).chat([ChatMessage("user", "Explain.")])
