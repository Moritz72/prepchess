from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi_oidc.auth import get_auth
from fastapi_oidc.types import IDToken

from prepchess import config

security = HTTPBearer()
get_auth_token = get_auth(
    client_id="account",
    audience=config.oidc_audience,
    base_authorization_server_uri=str(config.oidc_url).strip("/"),
    issuer=str(config.oidc_issuer).strip("/"),
    signature_cache_ttl=3600,
)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> IDToken:
    """Verify the JWT in the Authorization header."""
    return get_auth_token(f"Bearer {credentials.credentials}")


AuthorizedUser = Annotated[IDToken, Depends(get_current_user)]
