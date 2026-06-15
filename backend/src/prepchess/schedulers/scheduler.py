from typing import Protocol

from sqlalchemy.ext.asyncio import AsyncSession

from prepchess.models.db import Move, Repertoire


class Scheduler(Protocol):
    """Scheduler for training."""

    async def get_move(self, repertoire: Repertoire, *, session: AsyncSession) -> Move:
        """Return the next move to train."""

    async def update_move(
        self,
        move: Move,
        repertoire: Repertoire,
        *,
        correct: bool,
        session: AsyncSession,
    ) -> None:
        """Update the given move based on the given outcome."""
