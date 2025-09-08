from enum import Enum

from ipearl_python_commons.types.base_service_exception import BaseServiceError


class PythonCommonsError(Enum):
    IPEARL_0001 = BaseServiceError("IPEARL_0001", "Invalid request to Secrets Manager")
    IPEARL_0002 = BaseServiceError("IPEARL_0002", "Something went wrong while fetching secrets")
    IPEARL_0003 = BaseServiceError("IPEARL_0003", "Requested secret not found")
    IPEARL_0004 = BaseServiceError("IPEARL_0004", "Invalid or tampered JWT token")
    IPEARL_0005 = BaseServiceError("IPEARL_0005", "Missing or invalid claims in JWT token")
    IPEARL_0006 = BaseServiceError("IPEARL_0006", "Client session is invalid or not set")
    IPEARL_0007 = BaseServiceError("IPEARL_0007", "Error fetching response from the server")
