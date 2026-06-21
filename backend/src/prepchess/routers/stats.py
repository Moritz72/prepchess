import chess
from fastapi import APIRouter, status

from prepchess.graphs import traverse_edges_dfs
from prepchess.models import BasePosition
from prepchess.models.responses import AccumulativeStatsResponse, MoveStatResponse
from prepchess.repos import MoveStatRepo
from prepchess.routers.common import Fen, VerifiedRepertoire
from prepchess.singletons import db_manager

stats_router = APIRouter(prefix="/stats", tags=["Stats"])


@stats_router.get(
    "/{repertoireId}",
    response_model=list[MoveStatResponse],
    status_code=status.HTTP_200_OK,
    summary="Get Stats",
    response_description="Move stats",
)
async def get_stats(fen: Fen, repertoire: VerifiedRepertoire) -> list[MoveStatResponse]:
    """Return the stats for the given position."""
    async with db_manager.get_session() as session:
        stats = await MoveStatRepo.get_position_stats(fen, repertoire, session=session)
    return [MoveStatResponse.from_instance(stat) for stat in stats]


@stats_router.get(
    "/{repertoireId}/accumulative",
    response_model=AccumulativeStatsResponse,
    status_code=status.HTTP_200_OK,
    summary="Get Accumulative Stats",
    response_description="Accumulative stats",
)
async def get_accumulative_stats(
    branch: Fen, repertoire: VerifiedRepertoire
) -> AccumulativeStatsResponse:
    """Return accumulative stats for all moves within given branch."""
    async with db_manager.get_session() as session:
        graph = await MoveStatRepo.get_graph(repertoire, session=session)

    source_node = BasePosition.get_hash_from_fen(branch)
    skip_odd = chess.Board(branch).turn == repertoire.color.value
    stats = AccumulativeStatsResponse()

    for edge in traverse_edges_dfs(
        graph, source_node=source_node, skip_even=not skip_odd, skip_odd=skip_odd
    ):
        times_played, correct = edge.value
        stats.times_played += times_played

        if correct:
            stats.times_correct += times_played
        else:
            stats.times_incorrect += times_played

    return stats
