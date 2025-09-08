from uuid import uuid4

from starlette.datastructures import Headers, MutableHeaders
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from ipearl_python_commons.common_context import request_id


class TrackRequestMiddleware:
    def __init__(self, app: ASGIApp):
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        """
        ASGI middleware entry point that injects a unique request ID into each HTTP request.

        Args:
            scope (Scope): The ASGI connection scope dictionary.
            receive (Receive): The ASGI receive callable.
            send (Send): The ASGI send callable.

        Behavior:
            - For non-HTTP requests, forwards the call to the next app without modification.
            - For HTTP requests, extracts the "X-Request-ID" header if present, or generates a new UUID.
            - Sets the request ID in the context for downstream usage.
            - Ensures the "X-Request-ID" header is included in the HTTP response.

        Returns:
            None
        """
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        headers = Headers(scope=scope)
        req_id_header = headers.get("X-Request-ID")
        request_id.set(req_id_header or str(uuid4()))

        async def send_with_req_id(message: Message):
            if message["type"] == "http.response.start":
                headers = MutableHeaders(scope=message)
                headers["X-Request-ID"] = request_id.get() # type: ignore
            await send(message)

        await self.app(scope, receive, send_with_req_id)
        return
