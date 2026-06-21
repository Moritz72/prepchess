from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi_oidc.auth import get_auth

from prepchess import config
from prepchess.models.db import User
from prepchess.singletons import db_manager

security = HTTPBearer()
get_auth_token = get_auth(
    client_id="account",
    audience=config.oidc_audience,
    base_authorization_server_uri=str(config.oidc_url).strip("/"),
    issuer=str(config.oidc_issuer).strip("/"),
    signature_cache_ttl=3600,
)


async def get_verified_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> User:
    """Verify the JWT in the Authorization header."""
    id_token = get_auth_token(f"Bearer {credentials.credentials}")

    async with db_manager.get_session() as session:
        user = await session.get(User, id_token.sub)

        if user is None:
            user = User(sub=id_token.sub)
            session.add(user)
            await session.commit()

    return user
