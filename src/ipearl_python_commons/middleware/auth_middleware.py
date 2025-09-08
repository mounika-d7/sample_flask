from starlette import status
from starlette.datastructures import Headers
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from ipearl_python_commons.common_context import jwt_token, user_claims
from ipearl_python_commons.configs.internal_auth_config import InternalAuthConfig
from ipearl_python_commons.types.base_service_exception import BaseServiceError
from ipearl_python_commons.utils.jwt_utils import JwtUtils


class AuthAsgiMiddleware:
    def __init__(self, app: ASGIApp):
        self.app = app
        self.jwt_utils = JwtUtils()
        self.internal_auth_config = InternalAuthConfig()

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """
        ASGI middleware entry point for authentication.

        Args:
            scope (Scope): The ASGI connection scope dictionary.
            receive (Receive): The ASGI receive callable.
            send (Send): The ASGI send callable.

        Returns:
            None

        Description:
            - Processes only HTTP requests; passes through other types.
            - If path is internal, validates api key
            - For public path, extracts the 'Authorization' header from the request.
            - If the token is missing, responds with 401 Unauthorized.
            - Strips the 'Bearer' prefix and sets the JWT token in context.
            - Validates the JWT token and sets user claims in context.
            - If validation fails, responds with 403 Forbidden.
            - On success, forwards the request to the next ASGI app.
            - Skips any health checks
            - Blocks any other path
        """
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        headers = Headers(scope=scope)
        path: str = scope["path"]

        if path.startswith("/internal"):
            api_key = headers.get("X-Internal-API-Key", "").strip()
            if api_key != self.internal_auth_config.api_key.get_secret_value():
                response = JSONResponse(
                    content={"error": "User not authorized"},
                    status_code=status.HTTP_401_UNAUTHORIZED,
                )
                return await response(scope, receive, send)

        elif path.startswith("/public"):
            token = headers.get("Authorization")
            if not token:
                response = JSONResponse(
                    content={"error": "User not authorized"},
                    status_code=status.HTTP_401_UNAUTHORIZED,
                )
                return await response(scope, receive, send)

            token = token.removeprefix("bearer").strip()
            jwt_token.set(token)

            try:
                claims = self.jwt_utils.get_validated_claims(token)
                user_claims.set(claims)
            except BaseServiceError:
                response = JSONResponse(
                    content={"error": "Operation not permitted"},
                    status_code=status.HTTP_403_FORBIDDEN,
                )
                return await response(scope, receive, send)

        elif path.startswith("/health"):
            # Skip auth for health checks
            pass

        else:
            response = JSONResponse(
                content={"error": "Unrecognized API router"},
                status_code=status.HTTP_403_FORBIDDEN,
            )
            return await response(scope, receive, send)

        await self.app(scope, receive, send)
        return
