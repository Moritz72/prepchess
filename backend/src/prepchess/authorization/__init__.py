from typing import Annotated

from fastapi import Depends

from prepchess import config
from prepchess.models.db import User

if config.oidc_url is not None and config.oidc_issuer is not None:
    from prepchess.authorization.oidc import get_verified_user
else:
    from prepchess.authorization.standard import (  # type: ignore[assignment]
        get_verified_user,
    )

VerifiedUser = Annotated[User, Depends(get_verified_user)]

__all__ = ["VerifiedUser", "get_verified_user"]
