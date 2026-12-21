"""Load and validate the configuration required by the Ollama provider."""

from pydantic import Field, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict

from sr_assistant.settings import PROJECT_ROOT


class OllamaSettings(BaseSettings):
    """Read Ollama settings from explicit values, the environment, or .env."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        env_prefix="SR_OLLAMA_",
        env_parse_none_str="null",
        env_ignore_empty=True,
        str_strip_whitespace=True,
        extra="ignore",
    )

    base_url: HttpUrl
    model: str = Field(min_length=1)
    context_tokens: int = Field(gt=0)
    timeout_seconds: float | None = Field(gt=0, allow_inf_nan=False)
    max_output_tokens: int | None = Field(default=None, gt=0)
    request_thinking: bool | None = True
    