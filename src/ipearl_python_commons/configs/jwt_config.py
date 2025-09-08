from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from ipearl_python_commons.vault.secrets_manager import secrets_manager


class JwtConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="JWT_",
        case_sensitive=False,
    )
    secret_key_name: str = Field(default="jwt_secret_key", min_length=1, max_length=512)
    secret_key: SecretStr = Field(
        default_factory=lambda data: SecretStr(secret_value=secrets_manager.get_secret(data["secret_key_name"])),
        min_length=8,
        max_length=512,
    )
    algorithm: str = Field(default="HS256", min_length=3, max_length=10)
    access_token_expires: int = Field(default=3600, ge=1, le=3600)
    refresh_token_expires: int = Field(default=86400, ge=1, le=86400)
