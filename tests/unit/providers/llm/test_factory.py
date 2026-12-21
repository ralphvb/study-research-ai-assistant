"""Verify provider selection and construction without loading real settings."""

from unittest.mock import Mock, call

import pytest
from pydantic import ValidationError

from sr_assistant.providers.llm import factory
from sr_assistant.providers.llm.errors import ConfigurationError


@pytest.fixture
def constructors(monkeypatch: pytest.MonkeyPatch) -> dict[str, Mock]:
    """Replace settings and client construction at the factory boundary."""
    replacements = {
        "OllamaSettings": Mock(),
        "OllamaClient": Mock(),
        "OpenAISettings": Mock(),
        "OpenAIClient": Mock(),
    }
    for name, replacement in replacements.items():
        monkeypatch.setattr(factory, name, replacement)
    return replacements


@pytest.fixture
def validation_error() -> ValidationError:
    """Provide a validation failure without reading environment values."""
    return ValidationError.from_exception_data(
        "ProviderSettings",
        [{"type": "missing", "loc": ("model",), "input": {}}],
    )


@pytest.mark.parametrize(
    ("provider", "settings_name", "client_name"),
    [
        ("ollama", "OllamaSettings", "OllamaClient"),
        ("openai", "OpenAISettings", "OpenAIClient"),
    ],
)
def test_constructs_only_the_selected_provider(
    constructors: dict[str, Mock],
    provider: factory.Provider,
    settings_name: str,
    client_name: str,
) -> None:
    """Pass selected settings to its client and leave the other provider idle."""
    result = factory.create_client(provider)

    selected_settings = constructors[settings_name]
    selected_client = constructors[client_name]
    selected_settings.assert_called_once_with()
    selected_client.assert_called_once_with(selected_settings.return_value)
    assert result is selected_client.return_value
    selected_client.return_value.chat.assert_not_called()

    for name, constructor in constructors.items():
        if name not in {settings_name, client_name}:
            constructor.assert_not_called()


@pytest.mark.parametrize(
    "provider",
    ["", "unknown", "OpenAI", " openai ", None, 42],
)
def test_rejects_unsupported_providers_before_construction(
    constructors: dict[str, Mock],
    provider: object,
) -> None:
    """Reject unsupported identifiers before loading any configuration."""
    with pytest.raises(ConfigurationError, match="Unsupported model provider"):
        factory.create_client(provider)

    for constructor in constructors.values():
        constructor.assert_not_called()


@pytest.mark.parametrize(
    ("provider", "settings_name"),
    [("ollama", "OllamaSettings"), ("openai", "OpenAISettings")],
)
def test_translates_settings_validation_failures(
    constructors: dict[str, Mock],
    validation_error: ValidationError,
    provider: factory.Provider,
    settings_name: str,
) -> None:
    """Expose invalid settings through the common configuration error."""
    constructors[settings_name].side_effect = validation_error

    with pytest.raises(ConfigurationError) as caught:
        factory.create_client(provider)

    assert str(caught.value) == f"Missing or invalid configuration for {provider}."
    assert caught.value.__cause__ is validation_error
    constructors[settings_name].assert_called_once_with()

    for name, constructor in constructors.items():
        if name != settings_name:
            constructor.assert_not_called()


@pytest.mark.parametrize(
    ("provider", "component_name"),
    [
        ("ollama", "OllamaSettings"),
        ("ollama", "OllamaClient"),
        ("openai", "OpenAISettings"),
        ("openai", "OpenAIClient"),
    ],
)
def test_preserves_unexpected_programming_errors(
    constructors: dict[str, Mock],
    provider: factory.Provider,
    component_name: str,
) -> None:
    """Allow unexpected construction defects to surface for diagnosis."""
    original = RuntimeError("Unexpected defect")
    constructors[component_name].side_effect = original

    with pytest.raises(RuntimeError) as caught:
        factory.create_client(provider)

    assert caught.value is original


@pytest.mark.parametrize(
    ("provider", "settings_name", "client_name"),
    [
        ("ollama", "OllamaSettings", "OllamaClient"),
        ("openai", "OpenAISettings", "OpenAIClient"),
    ],
)
def test_builds_fresh_clients_and_settings_for_each_call(
    constructors: dict[str, Mock],
    provider: factory.Provider,
    settings_name: str,
    client_name: str,
) -> None:
    """Construct independent clients from newly loaded settings on each call."""
    settings_instances = [Mock(), Mock()]
    client_instances = [Mock(), Mock()]
    constructors[settings_name].side_effect = settings_instances
    constructors[client_name].side_effect = client_instances

    first = factory.create_client(provider)
    second = factory.create_client(provider)

    assert first is client_instances[0]
    assert second is client_instances[1]
    assert first is not second
    assert constructors[settings_name].call_args_list == [call(), call()]
    assert constructors[client_name].call_args_list == [
        call(settings_instances[0]),
        call(settings_instances[1]),
    ]
    for client in client_instances:
        client.chat.assert_not_called()
