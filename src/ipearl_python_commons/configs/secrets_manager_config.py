from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class SecretsManagerConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SECRETS_MANAGER_",
        case_sensitive=False,
    )
    region: str = Field(default="ap-south-1", min_length=5, max_length=20)
    secret_id: str = Field(default="ipearl_secrets", min_length=1, max_length=512)
