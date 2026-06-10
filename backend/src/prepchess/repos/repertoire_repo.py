from typing import TYPE_CHECKING

from sqlmodel import select

from prepchess.models.db import Repertoire

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession


class RepertoireRepo:
    """Repo for repertoires."""

    @classmethod
    async def get_by_sub(cls, sub: str, *, session: AsyncSession) -> list[Repertoire]:
        """Return all repertoires for the given user sub."""
        result = await session.execute(
            select(Repertoire).where(Repertoire.user_sub == sub)
        )
        return list(result.scalars().all())
