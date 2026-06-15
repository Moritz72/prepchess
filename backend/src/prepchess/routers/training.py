from typing import Annotated

from fastapi import APIRouter, Query, status

from prepchess.enums import SchedulerType
from prepchess.models.requests import TrainingMoveRequest
from prepchess.models.responses import TrainingMoveResponse
from prepchess.repos import MoveRepo
from prepchess.routers.authorization import VerifiedRepertoire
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
    "/{repertoire_id}",
    response_model=list[str],
    status_code=status.HTTP_200_OK,
    summary="Get Line",
    response_description="A list of moves",
)
async def get_line_request(
    repertoire: VerifiedRepertoire, scheduler_type: Scheduler = SchedulerType.FSRS
) -> list[str]:
    """Return the next line to train."""
    scheduler = scheduler_registry[scheduler_type]

    async with db_manager.get_session() as session:
        move = await scheduler.get_move(repertoire, session=session)
        line = await MoveRepo.get_line(move, session=session)

    return [move.uci for move in line]


@training_router.post(
    "/{repertoire_id}",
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
        moves = await MoveRepo.get_list(data.fen, repertoire, session=session)
        uci_dict = {move.uci: move for move in moves}
        correct = data.move in uci_dict
        update_moves = (uci_dict[data.move],) if correct else uci_dict.values()

        for move in update_moves:
            await scheduler.update_move(
                move, repertoire, correct=correct, session=session
            )
        await session.commit()

    return TrainingMoveResponse(correct=correct, moves=list(uci_dict.keys()))
