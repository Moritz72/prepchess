from typing import Annotated

import chess
from fastapi import APIRouter, Query, status

from prepchess.enums import SchedulerType
from prepchess.models import BaseMove
from prepchess.models.requests import TrainingMoveRequest
from prepchess.models.responses import TrainingMoveResponse
from prepchess.repos import MoveRepo, MoveStatRepo
from prepchess.routers.common import Fen, VerifiedRepertoire
from prepchess.schedulers import scheduler_registry
from prepchess.singletons import db_manager

training_router = APIRouter(prefix="/training", tags=["Training"])

Scheduler = Annotated[
    SchedulerType,
    Query(
        title="Scheduler",
        description="The scheduler to use for training.",
        examples=[SchedulerType.FSRS],
    ),
]


@training_router.get(
    "/{repertoireId}",
    response_model=list[str],
    status_code=status.HTTP_200_OK,
    summary="Get Line",
    response_description="A list of moves",
)
async def get_line_request(
    repertoire: VerifiedRepertoire,
    scheduler_type: Scheduler = SchedulerType.FSRS,
    branch: Fen = chess.STARTING_FEN,
) -> list[str]:
    """Return the next line to train."""
    scheduler = scheduler_registry[scheduler_type]

    async with db_manager.get_session() as session:
        line = await scheduler.get_line(repertoire, branch=branch, session=session)

    return [move.uci for move in line]


@training_router.post(
    "/{repertoireId}",
    response_model=TrainingMoveResponse,
    status_code=status.HTTP_200_OK,
    summary="Submit Move",
    response_description="An evaluation and a list of moves",
)
async def submit_move_request(
    data: TrainingMoveRequest,
    repertoire: VerifiedRepertoire,
    scheduler_type: Scheduler = SchedulerType.FSRS,
) -> TrainingMoveResponse:
    """Submit the chosen move."""
    scheduler = scheduler_registry[scheduler_type]

    async with db_manager.get_session() as session:
        move = BaseMove.from_data(data.fen, data.uci, repertoire.id)
        moves = await MoveRepo.get_choices(data.fen, repertoire, session=session)

        uci_dict = {move.uci: move for move in moves}
        correct = data.uci in uci_dict

        await MoveStatRepo.increment(move, correct=correct, session=session)

        schedule_moves = (uci_dict[data.uci],) if correct else uci_dict.values()
        for schedule_move in schedule_moves:
            await scheduler.update_move(
                schedule_move, repertoire, correct=correct, session=session
            )

        await session.commit()

    return TrainingMoveResponse(correct=correct, ucis=list(uci_dict.keys()))


@training_router.delete(
    "/{repertoireId}",
    response_model=None,
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Reset Schedule",
    response_description="No content",
)
async def reset_schedule_request(
    repertoire: VerifiedRepertoire, scheduler_type: Scheduler = SchedulerType.FSRS
) -> None:
    """Reset the training schedule."""
    scheduler = scheduler_registry[scheduler_type]

    async with db_manager.get_session() as session:
        await scheduler.reset(repertoire, session=session)
        await session.commit()
