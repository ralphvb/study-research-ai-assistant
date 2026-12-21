"""Verify Ollama configuration without contacting a model provider."""

import os
from pathlib import Path

import pytest
from pydantic import ValidationError

from sr_assistant.providers.llm.ollama.settings import OllamaSettings


@pytest.fixture(autouse=True)
def isolate_ollama_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep machine-specific Ollama variables outside each test."""
    for name in tuple(os.environ):
        if name.upper().startswith("SR_OLLAMA_"):
            monkeypatch.delenv(name)


@pytest.fixture
def settings_values() -> dict[str, object]:
    """Provide valid settings independent of the local environment file."""
    return {
        "base_url": "http://localhost:11434",
        "model": "example-model:latest",
        "context_tokens": 8192,
        "timeout_seconds": 300.0,
    }


def test_loads_typed_environment_values(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Convert environment strings into the provider's expected types."""
    values = {
        "SR_OLLAMA_BASE_URL": "http://localhost:11434",
        "SR_OLLAMA_MODEL": "  example-model:latest  ",
        "SR_OLLAMA_CONTEXT_TOKENS": "8192",
        "SR_OLLAMA_TIMEOUT_SECONDS": "300",
        "SR_OLLAMA_MAX_OUTPUT_TOKENS": "512",
        "SR_OLLAMA_REQUEST_THINKING": "false",
    }
    for name, value in values.items():
        monkeypatch.setenv(name, value)

    settings = OllamaSettings(_env_file=None)

    assert str(settings.base_url) == "http://localhost:11434/"
    assert settings.model == "example-model:latest"
    assert settings.context_tokens == 8192
    assert settings.timeout_seconds == 300.0
    assert settings.max_output_tokens == 512
    assert settings.request_thinking is False


@pytest.mark.parametrize(
    "field_name",
    ["base_url", "model", "context_tokens", "timeout_seconds"],
)
def test_requires_explicit_connection_settings(
    settings_values: dict[str, object],
    field_name: str,
) -> None:
    """Report each missing required setting before client construction."""
    settings_values.pop(field_name)

    with pytest.raises(ValidationError) as caught:
        OllamaSettings(_env_file=None, **settings_values)

    assert any(
        error["loc"] == (field_name,) and error["type"] == "missing"
        for error in caught.value.errors()
    )


@pytest.mark.parametrize(
    ("field_name", "value"),
    [
        ("base_url", "not a URL"),
        ("base_url", "ftp://localhost"),
        ("model", ""),
        ("model", "   "),
        ("context_tokens", 0),
        ("context_tokens", -1),
        ("timeout_seconds", 0),
        ("timeout_seconds", -1),
        ("timeout_seconds", float("inf")),
        ("timeout_seconds", float("nan")),
        ("max_output_tokens", 0),
        ("max_output_tokens", -1),
        ("request_thinking", "sometimes"),
    ],
)
def test_rejects_invalid_settings(
    settings_values: dict[str, object],
    field_name: str,
    value: object,
) -> None:
    """Reject invalid addresses, blank models, and incompatible options."""
    settings_values[field_name] = value

    with pytest.raises(ValidationError) as caught:
        OllamaSettings(_env_file=None, **settings_values)

    assert any(
        error["loc"] == (field_name,)
        for error in caught.value.errors()
    )


@pytest.mark.parametrize(
    "field_name",
    ["timeout_seconds", "max_output_tokens", "request_thinking"],
)
def test_accepts_explicit_null_from_environment(
    settings_values: dict[str, object],
    monkeypatch: pytest.MonkeyPatch,
    field_name: str,
) -> None:
    """Interpret null as None only for settings that allow its meaning."""
    settings_values.pop(field_name, None)
    monkeypatch.setenv(f"SR_OLLAMA_{field_name.upper()}", "null")

    settings = OllamaSettings(_env_file=None, **settings_values)

    assert getattr(settings, field_name) is None


def test_ignores_empty_optional_environment_values(
    settings_values: dict[str, object],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Retain optional defaults when environment entries are empty."""
    monkeypatch.setenv("SR_OLLAMA_MAX_OUTPUT_TOKENS", "")
    monkeypatch.setenv("SR_OLLAMA_REQUEST_THINKING", "")

    settings = OllamaSettings(_env_file=None, **settings_values)

    assert settings.max_output_tokens is None
    assert settings.request_thinking is True


def test_ignores_empty_required_environment_values(
    settings_values: dict[str, object],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Treat an empty required environment entry as missing configuration."""
    settings_values.pop("model")
    monkeypatch.setenv("SR_OLLAMA_MODEL", "")

    with pytest.raises(ValidationError) as caught:
        OllamaSettings(_env_file=None, **settings_values)

    assert any(
        error["loc"] == ("model",) and error["type"] == "missing"
        for error in caught.value.errors()
    )


def test_loads_shared_dotenv_with_defined_precedence(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Prioritize explicit values over environment values and dotenv values."""
    env_file = tmp_path / ".env"
    env_file.write_text(
        "SR_OLLAMA_BASE_URL=http://localhost:11434\n"
        "SR_OLLAMA_MODEL=file-model:latest\n"
        "SR_OLLAMA_CONTEXT_TOKENS=8192\n"
        "SR_OLLAMA_TIMEOUT_SECONDS=300\n"
        "SR_OPENAI_MODEL=unrelated-model\n",
        encoding="utf-8",
    )

    from_file = OllamaSettings(_env_file=env_file)
    assert from_file.model == "file-model:latest"
    assert from_file.context_tokens == 8192
    assert from_file.timeout_seconds == 300.0

    monkeypatch.setenv("SR_OLLAMA_MODEL", "environment-model:latest")
    from_environment = OllamaSettings(_env_file=env_file)
    assert from_environment.model == "environment-model:latest"

    explicit = OllamaSettings(
        _env_file=env_file,
        model="explicit-model:latest",
    )
    assert explicit.model == "explicit-model:latest"