"""Load and validate machine-specific settings for the OpenAI client."""

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from bootstrap.settings import PROJECT_ROOT


class OpenAISettings(BaseSettings):
    """Load and validate the settings required for cloud interferance."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        hide_input_in_errors=True,
    )

    api_key: SecretStr = Field(min_length=1, validation_alias="OPENAI_API_KEY")

    model: str = Field(
        min_length=1,
        validation_alias="SR_OPENAI_MODEL",
    )

    timeout_seconds: float = Field(
        gt=0, allow_inf_nan=False, validation_alias="SR_OPENAI_TIMEOUT_SECONDS"
    )
