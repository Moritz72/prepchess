from typing import Protocol

from sqlalchemy.ext.asyncio import AsyncSession

from prepchess.models.db import Move, Repertoire


class Scheduler(Protocol):
    """Scheduler for training."""

    async def get_line(
        self, repertoire: Repertoire, *, branch: str, session: AsyncSession
    ) -> list[Move]:
        """Return the next line to train."""

    async def update_move(
        self,
        move: Move,
        repertoire: Repertoire,
        *,
        correct: bool,
        session: AsyncSession,
    ) -> None:
        """Update the given move based on the given outcome."""

    async def reset(self, repertoire: Repertoire, *, session: AsyncSession) -> None:
        """Reset the schedule."""
