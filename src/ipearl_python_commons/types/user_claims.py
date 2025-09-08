from pydantic import BaseModel


class UserClaims(BaseModel):
    sub: str
    roles: set[str]
    org_id: str
