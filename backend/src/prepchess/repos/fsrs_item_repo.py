from collections import defaultdict
from datetime import datetime
from typing import cast

from sqlalchemy.engine import Result
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.functions import coalesce
from sqlmodel import and_, asc, col, delete, select

from prepchess.graphs import Graph, GraphEdge
from prepchess.models.db import FsrsItem, Move, Repertoire


class FsrsItemRepo:
    """Repo for FSRS items."""

    @classmethod
    async def get_graph(
        cls, repertoire: Repertoire, *, session: AsyncSession
    ) -> Graph[datetime | None]:
        """Return the graph for the give repertoire."""
        statement = (
            select(
                Move.from_position,
                Move.encoding,
                Move.to_position,
                coalesce(FsrsItem.due, None).label("due"),
            )
            .select_from(Move)
            .outerjoin(
                FsrsItem,
                and_(
                    FsrsItem.encoding == Move.encoding,
                    FsrsItem.from_position == Move.from_position,
                    FsrsItem.repertoire_id == Move.repertoire_id,
                ),
            )
            .where(Move.repertoire_id == repertoire.id)
            .order_by(asc(Move.rank))
        )

        result = cast(
            "Result[tuple[int, int, int, datetime | None]]",
            await session.execute(statement),
        )

        graph = defaultdict(list)
        for node_id, edge_id, target, value in result.all():
            graph[node_id].append(GraphEdge(edge_id, target, value))
        return graph

    @classmethod
    async def delete_all(cls, repertoire: Repertoire, *, session: AsyncSession) -> None:
        """Delete all items in the given repertoire."""
        if repertoire.id is None:
            return
        statement = delete(FsrsItem).where(col(FsrsItem.repertoire_id) == repertoire.id)
        await session.execute(statement)
