import fsrs
from sqlalchemy.ext.asyncio import AsyncSession

from prepchess.models.db import FsrsItem, Move, Repertoire
from prepchess.repos import FsrsItemRepo
from prepchess.schedulers.scheduler import Scheduler
from prepchess.utils import get_no_none


class FsrsScheduler(Scheduler):
    """Scheduler using FSRS."""

    def __init__(self) -> None:
        """Initialize the instance."""
        self._scheduler = fsrs.Scheduler()

    async def get_move(self, repertoire: Repertoire, *, session: AsyncSession) -> Move:
        """Return the most urgently due move."""
        items = await FsrsItemRepo.get_due(repertoire, limit=1, session=session)
        item = items[0]

        primary_key = (item.encoding, item.from_position, item.repertoire_id)
        return await get_no_none(Move, primary_key, session=session)

    async def update_move(
        self,
        move: Move,
        repertoire: Repertoire,  # noqa: ARG002
        *,
        correct: bool,
        session: AsyncSession,
    ) -> None:
        """Update the given move based on the given outcome."""
        rating = fsrs.Rating.Good if correct else fsrs.Rating.Again

        primary_key = (move.encoding, move.from_position, move.repertoire_id)
        item = await get_no_none(FsrsItem, primary_key, session=session)

        reviewed_card, _ = self._scheduler.review_card(item.card, rating)
        item.update(reviewed_card)
