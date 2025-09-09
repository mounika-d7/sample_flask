from json import JSONDecodeError
from typing import Any

from aiohttp.client import ClientTimeout
from aiohttp.client_exceptions import ClientConnectionError, ContentTypeError

from ipearl_python_commons.common_context import http_client_session
from ipearl_python_commons.configs.rest_client_config import RestClientConfig
from ipearl_python_commons.exceptions import PythonCommonsError
from ipearl_python_commons.logging.json_logger import JsonLogger
from ipearl_python_commons.utils.rest_client_utils import build_final_headers

_logger = JsonLogger(__name__)


class RestClient:
    """
    Asynchronous REST client for making HTTP requests with retry logic and error handling.

    Args:
        base_url (str): The base URL for the REST API.
        config (RestClientConfig): Configuration for the REST client, including timeout and retry settings.
        is_internal_api (bool): Flag indicating if the API is internal.
    """

    def __init__(
        self,
        *,
        base_url: str,
        is_internal_api: bool,
        config: RestClientConfig = RestClientConfig(),
    ):
        self.base_url = base_url
        self.config = config
        self.is_internal_api = is_internal_api

    async def get(self, path: str, **kwargs: Any) -> dict[str, Any] | str:
        """
        Sends an asynchronous HTTP GET request to the specified path.

        Args:
            path (str): The API endpoint path.
            **kwargs: Additional arguments for the request (e.g., headers, params).

        Returns:
            dict[str, Any] | str: The response payload parsed as JSON or text.

        Raises:
            PythonCommonsException: If the client session is unavailable or other errors occur.
        """
        client_session = http_client_session.get()
        if client_session is None:
            error = PythonCommonsError.IPEARL_0006.value
            _logger.exception(error.error_message)
            raise error
        final_headers = build_final_headers(
            headers=kwargs.get("headers", {}), is_internal_api=self.is_internal_api
        )
        _logger.debug(
            "Sending GET request",
            additional_fields={"url": f"{self.base_url}{path}"},
        )
        for _ in range(self.config.max_retries):
            try:
                async with client_session.get(
                    url=f"{self.base_url}{path}",
                    **kwargs,
                    headers=final_headers,
                    timeout=ClientTimeout(total=self.config.timeout),
                ) as response:
                    response.raise_for_status()
                    try:
                        response_payload = await response.json()
                    except (ContentTypeError, JSONDecodeError) as e:
                        _logger.warning(
                            "Failed parsing response as JSON, using fallback",
                            additional_fields={"actual_error": str(e)},
                        )
                        response_payload = await response.text()
                    _logger.debug(
                        "Received response",
                        additional_fields={
                            "status": response.status,
                            "payload": response_payload,
                        },
                    )
                    return response_payload
            except ClientConnectionError as e:
                _logger.warning(
                    "Error connecting to the server. Retrying...",
                    additional_fields={"actual_error": str(e)},
                )
                continue
            except Exception as e:
                error = PythonCommonsError.IPEARL_0007.value
                _logger.exception(error.error_message)
                raise error from e
        error = PythonCommonsError.IPEARL_0007.value
        _logger.exception(error.error_message)
        raise error

    async def post(self, path: str, **kwargs: Any) -> dict[str, Any] | str:
        """
        Sends an asynchronous HTTP POST request to the specified path.

        Args:
            path (str): The API endpoint path.
            **kwargs: Additional arguments for the request (e.g., headers, json, data).

        Returns:
            dict[str, Any] | str: The response payload parsed as JSON or text.

        Raises:
            PythonCommonsException: If the client session is unavailable or other errors occur.
        """
        client_session = http_client_session.get()
        if client_session is None:
            error = PythonCommonsError.IPEARL_0006.value
            _logger.exception(error.error_message)
            raise error
        final_headers = build_final_headers(
            headers=kwargs.get("headers", {}), is_internal_api=self.is_internal_api
        )
        _logger.debug(
            "Sending POST request",
            additional_fields={
                "url": f"{self.base_url}{path}",
                "json_payload": kwargs.get("json", None),
                "data_payload": kwargs.get("data", None),
            },
        )
        for _ in range(self.config.max_retries):
            try:
                async with client_session.post(
                    f"{self.base_url}{path}",
                    **kwargs,
                    headers=final_headers,
                    timeout=ClientTimeout(total=self.config.timeout),
                ) as response:
                    response.raise_for_status()
                    try:
                        response_payload = await response.json()
                    except (ContentTypeError, JSONDecodeError) as e:
                        _logger.warning(
                            "Failed parsing response as JSON, using fallback",
                            additional_fields={"actual_error": str(e)},
                        )
                        response_payload = await response.text()
                    _logger.debug(
                        "Received response",
                        additional_fields={
                            "status": response.status,
                            "payload": response_payload,
                        },
                    )
                    return response_payload
            except ClientConnectionError as e:
                _logger.warning(
                    "Error connecting to the server. Retrying...",
                    additional_fields={"actual_error": str(e)},
                )
                continue
            except Exception as e:
                error = PythonCommonsError.IPEARL_0007.value
                _logger.exception(error.error_message)
                raise error from e
        error = PythonCommonsError.IPEARL_0007.value
        _logger.exception(error.error_message)
        raise error

    async def put(self, path: str, **kwargs: Any) -> dict[str, Any] | str:
        """
        Sends an asynchronous HTTP PUT request to the specified path.

        Args:
            path (str): The API endpoint path.
            **kwargs: Additional arguments for the request (e.g., headers, json).

        Returns:
            dict[str, Any] | str: The response payload parsed as JSON or text.

        Raises:
            PythonCommonsException: If the client session is unavailable or other errors occur.
        """
        client_session = http_client_session.get()
        if client_session is None:
            error = PythonCommonsError.IPEARL_0006.value
            _logger.exception(error.error_message)
            raise error
        final_headers = build_final_headers(
            headers=kwargs.get("headers", {}), is_internal_api=self.is_internal_api
        )
        _logger.debug(
            "Sending PUT request",
            additional_fields={
                "url": f"{self.base_url}{path}",
                "json_payload": kwargs.get("json", None),
            },
        )
        for _ in range(self.config.max_retries):
            try:
                async with client_session.put(
                    f"{self.base_url}{path}",
                    **kwargs,
                    headers=final_headers,
                    timeout=ClientTimeout(total=self.config.timeout),
                ) as response:
                    response.raise_for_status()
                    try:
                        response_payload = await response.json()
                    except (ContentTypeError, JSONDecodeError) as e:
                        _logger.warning(
                            "Failed parsing response as JSON, using fallback",
                            additional_fields={"actual_error": str(e)},
                        )
                        response_payload = await response.text()
                    _logger.debug(
                        "Received response",
                        additional_fields={
                            "status": response.status,
                            "payload": response_payload,
                        },
                    )
                    return response_payload
            except ClientConnectionError as e:
                _logger.warning(
                    "Error connecting to the server. Retrying...",
                    additional_fields={"actual_error": str(e)},
                )
                continue
            except Exception as e:
                error = PythonCommonsError.IPEARL_0007.value
                _logger.exception(error.error_message)
                raise error from e
        error = PythonCommonsError.IPEARL_0007.value
        _logger.exception(error.error_message)
        raise error

    async def delete(self, path: str, **kwargs: Any) -> dict[str, Any] | str:
        """
        Sends an asynchronous HTTP DELETE request to the specified path.

        Args:
            path (str): The API endpoint path.
            **kwargs: Additional arguments for the request (e.g., headers).

        Returns:
            dict[str, Any] | str: The response payload parsed as JSON or text.

        Raises:
            PythonCommonsException: If the client session is unavailable or other errors occur.
        """
        client_session = http_client_session.get()
        if client_session is None:
            error = PythonCommonsError.IPEARL_0006.value
            _logger.exception(error.error_message)
            raise error
        final_headers = build_final_headers(
            headers=kwargs.get("headers", {}), is_internal_api=self.is_internal_api
        )
        _logger.debug(
            "Sending DELETE request",
            additional_fields={
                "url": f"{self.base_url}{path}",
            },
        )
        for _ in range(self.config.max_retries):
            try:
                async with client_session.delete(
                    f"{self.base_url}{path}",
                    **kwargs,
                    headers=final_headers,
                    timeout=ClientTimeout(total=self.config.timeout),
                ) as response:
                    response.raise_for_status()
                    try:
                        response_payload = await response.json()
                    except (ContentTypeError, JSONDecodeError) as e:
                        _logger.warning(
                            "Failed parsing response as JSON, using fallback",
                            additional_fields={"actual_error": str(e)},
                        )
                        response_payload = await response.text()
                    _logger.debug(
                        "Received response",
                        additional_fields={
                            "status": response.status,
                            "payload": response_payload,
                        },
                    )
                    return response_payload
            except ClientConnectionError as e:
                _logger.warning(
                    "Error connecting to the server. Retrying...",
                    additional_fields={"actual_error": str(e)},
                )
                continue
            except Exception as e:
                error = PythonCommonsError.IPEARL_0007.value
                _logger.exception(error.error_message)
                raise error from e
        error = PythonCommonsError.IPEARL_0007.value
        _logger.exception(error.error_message)
        raise error
