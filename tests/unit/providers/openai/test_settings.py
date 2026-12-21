"""Verify OpenAI configuration without reading real credentials or calling APIs."""

import json
import os
from pathlib import Path

import pytest
from pydantic import SecretStr, ValidationError

from sr_assistant.providers.llm.openai.settings import OpenAISettings


@pytest.fixture(autouse=True)
def isolate_openai_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep machine-specific OpenAI configuration outside each test."""
    for name in tuple(os.environ):
        normalized = name.upper()
        if normalized == "OPENAI_API_KEY" or normalized.startswith("SR_OPENAI_"):
            monkeypatch.delenv(name)


@pytest.fixture
def settings_values() -> dict[str, object]:
    """Provide complete settings using a credential with no API access."""
    return {
        "api_key": "test-only-credential",
        "model": "example-model",
        "timeout_seconds": 30.0,
    }


def test_loads_typed_environment_values(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Read the existing variable names and normalize their values."""
    monkeypatch.setenv("OPENAI_API_KEY", "  test-only-credential  ")
    monkeypatch.setenv("SR_OPENAI_MODEL", "  example-model  ")
    monkeypatch.setenv("SR_OPENAI_TIMEOUT_SECONDS", "30")

    settings = OpenAISettings(_env_file=None)

    assert isinstance(settings.api_key, SecretStr)
    assert settings.api_key.get_secret_value() == "test-only-credential"
    assert settings.model == "example-model"
    assert settings.timeout_seconds == 30.0


@pytest.mark.parametrize(
    ("field_name", "location"),
    [
        ("api_key", "OPENAI_API_KEY"),
        ("model", "model"),
        ("timeout_seconds", "timeout_seconds"),
    ],
)
def test_requires_each_setting(
    settings_values: dict[str, object],
    field_name: str,
    location: str,
) -> None:
    """Report required configuration before a client can be constructed."""
    settings_values.pop(field_name)

    with pytest.raises(ValidationError) as caught:
        OpenAISettings(_env_file=None, **settings_values)

    assert any(
        error["loc"] == (location,) and error["type"] == "missing"
        for error in caught.value.errors(include_input=False)
    )


@pytest.mark.parametrize("field_name", ["api_key", "model"])
@pytest.mark.parametrize("value", ["", "   ", "\n\t"])
def test_rejects_blank_text_settings(
    settings_values: dict[str, object],
    field_name: str,
    value: str,
) -> None:
    """Require credentials and model names that contain non-whitespace text."""
    settings_values[field_name] = value

    with pytest.raises(ValidationError):
        OpenAISettings(_env_file=None, **settings_values)


@pytest.mark.parametrize("field_name", ["api_key", "model"])
@pytest.mark.parametrize("value", [None, 42])
def test_rejects_non_string_settings(
    settings_values: dict[str, object],
    field_name: str,
    value: object,
) -> None:
    """Reject null or numeric values supplied for textual configuration."""
    settings_values[field_name] = value

    with pytest.raises(ValidationError):
        OpenAISettings(_env_file=None, **settings_values)


@pytest.mark.parametrize(
    "timeout",
    [0, -1, float("inf"), float("nan"), None, "not a number"],
)
def test_requires_a_positive_finite_timeout(
    settings_values: dict[str, object],
    timeout: object,
) -> None:
    """Require an explicit positive and finite timeout for cloud requests."""
    settings_values["timeout_seconds"] = timeout

    with pytest.raises(ValidationError) as caught:
        OpenAISettings(_env_file=None, **settings_values)

    assert any(
        error["loc"] == ("timeout_seconds",)
        for error in caught.value.errors(include_input=False)
    )


@pytest.mark.parametrize(
    ("field_name", "environment_name"),
    [
        ("api_key", "OPENAI_API_KEY"),
        ("model", "SR_OPENAI_MODEL"),
        ("timeout_seconds", "SR_OPENAI_TIMEOUT_SECONDS"),
    ],
)
def test_treats_empty_environment_values_as_missing(
    settings_values: dict[str, object],
    monkeypatch: pytest.MonkeyPatch,
    field_name: str,
    environment_name: str,
) -> None:
    """Treat blank template entries as absent required configuration."""
    settings_values.pop(field_name)
    monkeypatch.setenv(environment_name, "")

    with pytest.raises(ValidationError) as caught:
        OpenAISettings(_env_file=None, **settings_values)

    assert any(
        error["type"] == "missing" for error in caught.value.errors(include_input=False)
    )


def test_masks_credentials_in_representations(
    settings_values: dict[str, object],
) -> None:
    """Keep the credential outside normal object and JSON representations."""
    settings = OpenAISettings(_env_file=None, **settings_values)

    assert settings.api_key.get_secret_value() == "test-only-credential"
    assert "test-only-credential" not in str(settings)
    assert "test-only-credential" not in repr(settings)
    assert "test-only-credential" not in settings.model_dump_json()


def test_normalizes_secretstr_input(
    settings_values: dict[str, object],
) -> None:
    """Normalize an explicitly supplied SecretStr without losing masking."""
    settings_values["api_key"] = SecretStr("  test-only-credential  ")

    settings = OpenAISettings(_env_file=None, **settings_values)

    assert isinstance(settings.api_key, SecretStr)
    assert settings.api_key.get_secret_value() == "test-only-credential"


def test_hides_invalid_inputs_in_error_text(
    settings_values: dict[str, object],
) -> None:
    """Avoid displaying credential-bearing invalid input in error messages."""
    settings_values["api_key"] = {"unexpected": "test-only-credential"}

    with pytest.raises(ValidationError) as caught:
        OpenAISettings(_env_file=None, **settings_values)

    assert "test-only-credential" not in str(caught.value)
    details = caught.value.errors(include_input=False)
    assert "test-only-credential" not in json.dumps(details)


def test_loads_shared_dotenv_with_defined_precedence(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Prioritize explicit values over environment values and dotenv values."""
    env_file = tmp_path / ".env"
    env_file.write_text(
        "OPENAI_API_KEY=file-credential\n"
        "SR_OPENAI_MODEL=file-model\n"
        "SR_OPENAI_TIMEOUT_SECONDS=30\n"
        "SR_OLLAMA_MODEL=unrelated-model\n",
        encoding="utf-8",
    )

    from_file = OpenAISettings(_env_file=env_file)
    assert from_file.api_key.get_secret_value() == "file-credential"
    assert from_file.model == "file-model"
    assert from_file.timeout_seconds == 30.0

    monkeypatch.setenv("OPENAI_API_KEY", "environment-credential")
    monkeypatch.setenv("SR_OPENAI_MODEL", "environment-model")
    from_environment = OpenAISettings(_env_file=env_file)
    assert from_environment.api_key.get_secret_value() == "environment-credential"
    assert from_environment.model == "environment-model"

    explicit = OpenAISettings(
        _env_file=env_file,
        api_key="explicit-credential",
        model="explicit-model",
    )
    assert explicit.api_key.get_secret_value() == "explicit-credential"
    assert explicit.model == "explicit-model"
