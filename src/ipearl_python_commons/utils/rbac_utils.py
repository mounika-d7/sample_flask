from fastapi import HTTPException, status

from ipearl_python_commons.common_context import user_claims


def roles_required(roles: set[str]):
    """
    Checks if the current user has at least one of the required roles.

    Args:
        roles (set[str]): A set of role names required to access the resource.

    Raises:
        HTTPException: If user claims are missing (401 Unauthorized) or If the user does not have any of the required roles (403 Forbidden).
    """
    claims = user_claims.get()
    if claims is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",
        )
    if not roles.intersection(claims.roles):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Operation not permitted",
        )
