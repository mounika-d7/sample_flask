from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from ipearl_python_commons.vault.secrets_manager import secrets_manager


class InternalAuthConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="INTERNAL_AUTH_",
        case_sensitive=False,
    )
    api_key_name: str = Field(default="internal_services_secret_key", min_length=1, max_length=512)
    api_key: SecretStr = Field(
        default_factory=lambda data: SecretStr(secret_value=secrets_manager.get_secret(data["api_key_name"])),
        min_length=8,
        max_length=512,
    )
