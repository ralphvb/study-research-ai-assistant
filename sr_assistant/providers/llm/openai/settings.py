"""Load and validate the configuration required by the OpenAI provider."""

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from sr_assistant.settings import PROJECT_ROOT


class OpenAISettings(BaseSettings):
    """Read OpenAI settings while masking credentials in representations."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        env_prefix="SR_OPENAI_",
        env_ignore_empty=True,
        str_strip_whitespace=True,
        validate_by_name=True,
        hide_input_in_errors=True,
        extra="ignore",
    )

    api_key: SecretStr = Field(
        min_length=1,
        validation_alias="OPENAI_API_KEY",
    )
    model: str = Field(min_length=1)
    timeout_seconds: float = Field(gt=0, allow_inf_nan=False)

    @field_validator("api_key")
    @classmethod
    def _normalize_api_key(cls, value: SecretStr) -> SecretStr:
        """Remove surrounding whitespace and require a nonblank credential."""
        normalized = value.get_secret_value().strip()
        if not normalized:
            raise ValueError("api_key must not be blank.")
        return SecretStr(normalized)
