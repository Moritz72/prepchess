import io
from typing import Annotated

from fastapi import APIRouter, File, UploadFile, status

from prepchess.authorization import VerifiedUser
from prepchess.models.db import Repertoire
from prepchess.models.requests import RepertoireCreationRequest
from prepchess.models.responses import RepertoireResponse
from prepchess.repos import MoveRepo, RepertoireRepo
from prepchess.routers.common import VerifiedRepertoire
from prepchess.singletons import db_manager
from prepchess.utility import PgnParser

repertoires_router = APIRouter(prefix="/repertoires", tags=["Repertoire"])

PgnFile = Annotated[UploadFile, File(..., alias="file")]


@repertoires_router.get(
    "",
    response_model=list[RepertoireResponse],
    status_code=status.HTTP_200_OK,
    summary="Get Repertoires",
    response_description="A list of repertoires",
)
async def get_repertoires_request(user: VerifiedUser) -> list[RepertoireResponse]:
    """Return all repertoires of the given user."""
    async with db_manager.get_session() as session:
        repertoires = await RepertoireRepo.get_by_sub(user.sub, session=session)
    return [RepertoireResponse.from_instance(repertoire) for repertoire in repertoires]


@repertoires_router.post(
    "",
    response_model=RepertoireResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Repertoire",
    response_description="A repertoire",
)
async def create_repertoire_request(
    data: RepertoireCreationRequest, user: VerifiedUser
) -> RepertoireResponse:
    """Create a repertoire for the given user."""
    repertoire = Repertoire(name=data.name, color=data.color, user_sub=user.sub)

    async with db_manager.get_session() as session:
        session.add(repertoire)
        await session.commit()

    return RepertoireResponse.from_instance(repertoire)


@repertoires_router.delete(
    "/{repertoireId}",
    response_model=None,
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete Repertoire",
    response_description="No content",
)
async def delete_repertoire_request(repertoire: VerifiedRepertoire) -> None:
    """Delete the repertoire with the given ID."""
    async with db_manager.get_session() as session:
        await session.delete(repertoire)
        await session.commit()


@repertoires_router.get(
    "/{repertoireId}/tree",
    response_model=str,
    status_code=status.HTTP_200_OK,
    summary="Get Move Tree",
    response_description="A PGN string",
)
async def get_repertoire_tree_request(repertoire: VerifiedRepertoire) -> str:
    """Return the full move tree of the repertoire as a PGN string."""
    async with db_manager.get_session() as session:
        graph = await MoveRepo.get_graph(repertoire, session=session)
    return PgnParser.serialize(graph)


@repertoires_router.post(
    "/{repertoireId}/import",
    response_model=None,
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Import PGN",
    response_description="No content",
)
async def import_repertoire_pgn_request(
    repertoire: VerifiedRepertoire,
    pgn_file: PgnFile,
) -> None:
    """Import the given PGN file into the given repertoire."""
    content = await pgn_file.read()
    file_io = io.StringIO(content.decode("utf-8"))

    async with db_manager.get_session() as session:
        moves = await MoveRepo.get_all(repertoire, session=session)
    moves_new = PgnParser.parse_pgn(file_io, repertoire=repertoire, moves=moves)

    async with db_manager.get_session() as session:
        await MoveRepo.add(moves_new, session=session)
        await session.commit()
