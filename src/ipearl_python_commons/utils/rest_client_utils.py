from typing import Any

from ipearl_python_commons.common_context import internal_api_key, jwt_token, request_id


def build_final_headers(
    *, headers: dict[str, Any], is_internal_api: bool
) -> dict[str, Any]:
    """
    Builds the final HTTP headers dictionary for a request.

    If the request is for an internal API, adds the "X-Request-ID", "X-Internal-API-Key" and "Authorization" headers
    using values from `request_id`, `internal_api_key` and `jwt_token`. Then, merges any additional headers provided.

    Args:
        headers (dict[str, Any]): Additional headers to include in the request.
        is_internal_api (bool): Whether the request is for an internal API.

    Returns:
        dict[str, Any]: The complete headers dictionary for the request.
    """
    final_headers = {}
    if is_internal_api:
        final_headers["X-Request-ID"] = request_id.get()

        api_key = internal_api_key.get()
        if api_key:
            final_headers["X-Internal-API-Key"] = api_key.get_secret_value()

        auth_token = jwt_token.get()
        if auth_token:
            final_headers["Authorization"] = f"Bearer {jwt_token.get()}"

    final_headers.update(headers)
    return final_headers
