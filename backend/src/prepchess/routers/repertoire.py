from fastapi import APIRouter

from prepchess.authorization import AuthorizedUser
from prepchess.models.db import Repertoire
from prepchess.repos import RepertoireRepo
from prepchess.singletons import db_manager

repertoire_router = APIRouter(prefix="/repertoire", tags=["Repertoire"])


@repertoire_router.get("")
async def get_repertoires_request(user: AuthorizedUser) -> list[Repertoire]:
    """Return all repertoires of the given user."""
    async with db_manager.get_session() as session:
        return await RepertoireRepo.get_by_sub(user.sub, session=session)
