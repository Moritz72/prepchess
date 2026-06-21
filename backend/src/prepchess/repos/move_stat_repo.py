from collections import defaultdict
from typing import cast

from sqlalchemy.engine import Result
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import and_, asc, delete, desc, select, tuple_

from prepchess.graphs import Graph, GraphEdge
from prepchess.models import BaseMove, BasePosition
from prepchess.models.db import Move, MoveStat, Repertoire


class MoveStatRepo:
    """Repo for move stats."""

    @classmethod
    async def get_position_stats(
        cls, fen: str, repertoire: Repertoire, *, session: AsyncSession
    ) -> list[MoveStat]:
        """Return all move stats for the given position."""
        position_hash = BasePosition.get_hash_from_fen(fen)

        statement = (
            select(MoveStat)
            .where(
                MoveStat.from_position == position_hash,
                MoveStat.repertoire_id == repertoire.id,
            )
            .order_by(desc(MoveStat.correct), asc(MoveStat.encoding))
        )

        result = await session.execute(statement)
        return list(result.scalars().all())

    @classmethod
    async def get_graph(
        cls, repertoire: Repertoire, *, session: AsyncSession
    ) -> Graph[tuple[int, bool]]:
        """Return the graph for the give repertoire."""
        statement = (
            select(  # type: ignore[call-overload]
                MoveStat.from_position,
                MoveStat.encoding,
                Move.to_position,
                MoveStat.count,
                MoveStat.correct,
            )
            .select_from(MoveStat)
            .outerjoin(
                Move,
                and_(
                    Move.encoding == MoveStat.encoding,
                    Move.from_position == MoveStat.from_position,
                    Move.repertoire_id == MoveStat.repertoire_id,
                ),
            )
            .where(MoveStat.repertoire_id == repertoire.id)
            .order_by(desc(MoveStat.correct), asc(MoveStat.encoding))
        )

        result = cast(
            "Result[tuple[int, int, int | None, int, bool]]",
            await session.execute(statement),
        )

        graph = defaultdict(list)
        for node_id, edge_id, target, count, correct in result.all():
            graph[node_id].append(GraphEdge(edge_id, target, (count, correct)))
        return graph

    @classmethod
    async def increment(
        cls, move: BaseMove, *, correct: bool, session: AsyncSession
    ) -> None:
        """Increment the stat for the given move."""
        primary_key = (move.encoding, move.from_position, move.repertoire_id)
        stat = await session.get(MoveStat, primary_key)

        if stat is None:
            stat = MoveStat.from_move(move=move, correct=correct)
            session.add(stat)

        stat.count += 1

    @classmethod
    async def delete_list(
        cls,
        moves: list[BaseMove],
        *,
        session: AsyncSession,
    ) -> None:
        """Delete the stats for the given moves."""
        primary_keys = [
            (move.encoding, move.from_position, move.repertoire_id) for move in moves
        ]

        statement = delete(MoveStat).where(
            tuple_(
                MoveStat.encoding,
                MoveStat.from_position,
                MoveStat.repertoire_id,
            ).in_(primary_keys)
        )

        await session.execute(statement)
