from starlette import status
from starlette.datastructures import Headers
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from ipearl_python_commons.common_context import jwt_token, user_claims
from ipearl_python_commons.types.base_service_exception import BaseServiceError
from ipearl_python_commons.utils.jwt_utils import JwtUtils


class JwtAsgiMiddleware:
    def __init__(self, app: ASGIApp):
        self.app = app
        self.jwt_utils = JwtUtils()

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """
        ASGI middleware entry point for JWT authentication.

        Args:
            scope (Scope): The ASGI connection scope dictionary.
            receive (Receive): The ASGI receive callable.
            send (Send): The ASGI send callable.

        Returns:
            None

        Description:
            - Processes only HTTP requests; passes through other types.
            - Extracts the 'Authorization' header from the request.
            - If the token is missing, responds with 401 Unauthorized.
            - Strips the 'Bearer' prefix and sets the JWT token in context.
            - Validates the JWT token and sets user claims in context.
            - If validation fails, responds with 403 Forbidden.
            - On success, forwards the request to the next ASGI app.
        """
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        headers = Headers(scope=scope)
        token = headers.get("authorization")
        if not token:
            response = JSONResponse(
                content={"error": "User not authorized"},
                status_code=status.HTTP_401_UNAUTHORIZED,
            )
            return await response(scope, receive, send)

        token = token.lower().removeprefix("bearer").strip()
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

        await self.app(scope, receive, send)
        return
