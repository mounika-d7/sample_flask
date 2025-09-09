from json import loads

from boto3 import client  # type: ignore
from botocore.exceptions import ClientError  # type: ignore

from ipearl_python_commons.configs.secrets_manager_config import SecretsManagerConfig
from ipearl_python_commons.exceptions import PythonCommonsError
from ipearl_python_commons.logging.json_logger import JsonLogger

_logger = JsonLogger(__name__)


class _SecretsManager:
    """
    Internal class for managing secrets retrieved from AWS Secrets Manager.

    This class initializes a connection to AWS Secrets Manager using configuration
    provided by `SecretsManagerConfig`, fetches the secret value, and stores it
    in an internal dictionary for fast access. It provides a method to retrieve
    individual secrets by name.

    Error handling is performed for common AWS Secrets Manager exceptions, and
    custom errors from `PythonCommonsError` are raised and logged accordingly.

    Methods:
        get_secret(secret_name: str) -> str:
            Retrieves the value of the specified secret from the internal store.
            Raises a custom error if the secret is not found.
    """

    def __init__(self, *, config: SecretsManagerConfig = SecretsManagerConfig()):
        secrets_manager_client = client("secretsmanager", region_name=config.region)

        _logger.debug("Populating secret store from secrets manager")
        try:
            response = secrets_manager_client.get_secret_value(SecretId=config.secret_id)
        except ClientError as e:
            error_code = e.response["Error"]["Code"]
            match error_code:
                case (
                    "ResourceNotFoundException",
                    "InvalidParameterException",
                    "InvalidRequestException",
                ):
                    error = PythonCommonsError.IPEARL_0001.value
                case _:
                    error = PythonCommonsError.IPEARL_0002.value
            _logger.exception(error.error_message)
            raise error from e
        self._secret_store: dict[str, str] = loads(response["SecretString"])

    def get_secret(self, secret_name: str) -> str:
        """
        Retrieves the value of a secret from the secret store.

        Args:
            secret_name (str): The name of the secret to retrieve.

        Returns:
            str: The value of the requested secret.

        Raises:
            PythonCommonsError: If the secret is not found in the secret store.
        """
        _logger.debug("Fetching secret from secret store")
        secret_value = self._secret_store.get(secret_name)
        if secret_value is None:
            error = PythonCommonsError.IPEARL_0003.value
            _logger.exception(error.error_message, additional_fields={"secret_key": secret_name})
            raise error
        return secret_value


secrets_manager = _SecretsManager()
