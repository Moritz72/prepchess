from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi_oidc.auth import get_auth

from prepchess import config
from prepchess.models.db import Repertoire, User
from prepchess.routers.common import RepertoireId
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


async def get_verified_repertoire(
    repertoire_id: RepertoireId, user: User = Depends(get_verified_user)
) -> Repertoire:
    """Ensure the given user is allowed access to the given repertoire."""
    async with db_manager.get_session() as session:
        repertoire = await session.get(Repertoire, repertoire_id)

    if repertoire is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Repertoire not found"
        )

    if repertoire.user_sub != user.sub:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No permission for this repertoire",
        )

    return repertoire


VerifiedUser = Annotated[User, Depends(get_verified_user)]
VerifiedRepertoire = Annotated[Repertoire, Depends(get_verified_repertoire)]
