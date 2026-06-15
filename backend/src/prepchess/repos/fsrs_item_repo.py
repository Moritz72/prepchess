from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import col, select

from prepchess.models.db import FsrsItem, Move, Repertoire


class FsrsItemRepo:
    """Repo for FSRS items."""

    @classmethod
    async def add(cls, fsrs_items: list[FsrsItem], *, session: AsyncSession) -> None:
        """Add the given FSRS items."""
        index_elements = ["encoding", "from_position", "repertoire_id"]
        await session.execute(
            pg_insert(FsrsItem)
            .values([item.model_dump() for item in fsrs_items])
            .on_conflict_do_nothing(index_elements=index_elements)
        )
        await session.commit()

    @classmethod
    async def get_due(
        cls, repertoire: Repertoire, *, limit: int = 1, session: AsyncSession
    ) -> list[FsrsItem]:
        """Return the most urgently due FSRS item."""
        statement = (
            select(FsrsItem)
            .join(
                Move,
                (FsrsItem.encoding == Move.encoding)
                & (FsrsItem.from_position == Move.from_position)
                & (FsrsItem.repertoire_id == Move.repertoire_id),
            )
            .where(FsrsItem.repertoire_id == repertoire.id)
            .order_by(
                col(FsrsItem.due).is_(None).desc(),
                col(FsrsItem.due).asc(),
                col(Move.ply).asc(),
                col(FsrsItem.encoding).asc(),
            )
            .limit(limit)
        )

        result = await session.execute(statement)
        return list(result.scalars().all())
