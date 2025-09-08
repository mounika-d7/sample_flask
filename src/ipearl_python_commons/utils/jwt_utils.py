from joserfc.errors import BadSignatureError, JoseError
from joserfc.jwk import OctKey
from joserfc.jwt import JWTClaimsRegistry, decode

from ipearl_python_commons.configs.jwt_config import JwtConfig
from ipearl_python_commons.exceptions import PythonCommonsError
from ipearl_python_commons.logging.json_logger import JsonLogger
from ipearl_python_commons.types.user_claims import UserClaims

_logger = JsonLogger(__name__)


class JwtUtils:
    def __init__(self):
        jwt_config = JwtConfig()
        self.secret_key = OctKey.import_key(jwt_config.secret_key.get_secret_value())
        self.claims_registry = JWTClaimsRegistry()

    def get_validated_claims(self, token: str):
        """
        Validates a JWT token and returns the validated user claims.

        Decodes the provided JWT token using the configured secret key, validates the claims against the claims registry,
        and returns a UserClaims object if validation is successful.

        Args:
            token (str): The JWT token to be validated.

        Returns:
            UserClaims: The validated user claims extracted from the token.

        Raises:
            PythonCommonsError: If the token signature is invalid or if there is an error decoding the token.
        """
        try:
            payload = decode(token, key=self.secret_key)
            self.claims_registry.validate(payload.claims)
            _logger.debug("JWT token validated successfully")
            return UserClaims.model_validate(payload.claims)
        except BadSignatureError as e:
            error = PythonCommonsError.IPEARL_0004.value
            _logger.exception(error.error_message, additional_fields={"actual_error": str(e)})
            raise error from e
        except JoseError as e:
            error = PythonCommonsError.IPEARL_0005.value
            _logger.exception(error.error_message, additional_fields={"actual_error": str(e)})
            raise error from e
