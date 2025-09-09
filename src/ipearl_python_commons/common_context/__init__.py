from contextvars import ContextVar

from aiohttp import ClientSession
from pydantic import SecretStr

from ipearl_python_commons.types.user_claims import UserClaims

internal_api_key: ContextVar[SecretStr | None] = ContextVar(
    "internal_api_key", default=None
)
jwt_token: ContextVar[str | None] = ContextVar("jwt_token", default=None)
user_claims: ContextVar[UserClaims | None] = ContextVar("user_claims", default=None)
http_client_session: ContextVar[ClientSession | None] = ContextVar(
    "http_client_session", default=None
)
request_id: ContextVar[str | None] = ContextVar("request_id", default=None)
