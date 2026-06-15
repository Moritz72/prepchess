from fastapi import APIRouter, status

from prepchess.repos import MoveRepo
from prepchess.routers.authorization import VerifiedRepertoire
from prepchess.routers.common import Fen
from prepchess.singletons import db_manager

moves_router = APIRouter(prefix="/moves", tags=["Moves"])


@moves_router.get(
    "/{repertoire_id}",
    response_model=list[str],
    status_code=status.HTTP_200_OK,
    summary="Get Moves",
    response_description="A list of moves",
)
async def get_move_list(fen: Fen, repertoire: VerifiedRepertoire) -> list[str]:
    """Return all moves of the given repertoire in the given position."""
    async with db_manager.get_session() as session:
        moves = await MoveRepo.get_list(fen, repertoire, session=session)

    return [move.uci for move in moves]
