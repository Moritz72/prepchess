from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from prepchess.models.db import Position


class PositionRepo:
    """Repo for positions."""

    @classmethod
    async def add(cls, positions: list[Position], *, session: AsyncSession) -> None:
        """Add the given positions."""
        index_elements = ["hash"]
        await session.execute(
            pg_insert(Position)
            .values([position.model_dump() for position in positions])
            .on_conflict_do_nothing(index_elements=index_elements)
        )
