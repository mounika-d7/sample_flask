from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class RestClientConfig(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="REST_CLIENT_", case_sensitive=False)
    max_retries: int = Field(default=3, ge=1, le=5)
    timeout: float = Field(default=5.0, ge=1.0, le=500.0)
