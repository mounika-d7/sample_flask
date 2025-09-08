from typing import Any

from ipearl_python_commons.common_context import jwt_token, request_id
from ipearl_python_commons.configs.internal_auth_config import InternalAuthConfig


class RestClientUtils:
    def __init__(self):
        self.internal_auth_config = InternalAuthConfig()

    def build_final_headers(self, headers: dict[str, Any], *, is_internal_api: bool) -> dict[str, Any]:
        """
        Builds the final HTTP headers dictionary for a request.

        If the request is for an internal API, adds the "X-Request-ID", "X-Internal-API-Key" and "Authorization" headers
        using values from `request_id` and `jwt_token`. Then, merges any additional headers provided.

        Args:
            headers (dict[str, Any]): Additional headers to include in the request.
            is_internal_api (bool): Whether the request is for an internal API.

        Returns:
            dict[str, Any]: The complete headers dictionary for the request.
        """
        final_headers = {}
        if is_internal_api:
            final_headers["X-Request-ID"] = request_id.get()
            final_headers["X-Internal-API-Key"] = self.internal_auth_config.api_key.get_secret_value()
            final_headers["Authorization"] = f"Bearer {jwt_token.get()}"
        final_headers.update(headers)
        return final_headers
