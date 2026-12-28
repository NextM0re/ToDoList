from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.infrastructure.security.token_provider import AccessTokenClaims, read_access_token


bearer = HTTPBearer(bearerFormat="JWT")


async def get_current_identity(credentials: HTTPAuthorizationCredentials = Depends(bearer)) -> AccessTokenClaims:
    return read_access_token(credentials.credentials)
