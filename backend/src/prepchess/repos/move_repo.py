from collections import defaultdict
from typing import cast

from sqlalchemy.engine import Result
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import asc, insert, select, tuple_

from prepchess.graphs import Graph, GraphEdge
from prepchess.models import BaseMove, BasePosition
from prepchess.models.db import Move, Repertoire


class MoveRepo:
    """Repo for moves."""

    @classmethod
    async def get_all(
        cls,
        repertoire: Repertoire,
        *,
        session: AsyncSession,
    ) -> list[Move]:
        """Return a list of all moves in the given repertoire."""
        statement = select(Move).where(Move.repertoire_id == repertoire.id)
        result = await session.execute(statement)
        return list(result.scalars().all())

    @classmethod
    async def get_graph(
        cls, repertoire: Repertoire, *, session: AsyncSession
    ) -> Graph[str]:
        """Return the graph for the give repertoire."""
        statement = (
            select(Move.from_position, Move.encoding, Move.to_position, Move.san)
            .where(Move.repertoire_id == repertoire.id)
            .order_by(asc(Move.rank))
        )

        result = cast(
            "Result[tuple[int, int, int, str]]",
            await session.execute(statement),
        )

        graph = defaultdict(list)
        for node_id, edge_id, target, san in result.all():
            graph[node_id].append(GraphEdge(edge_id, target, san))
        return graph

    @classmethod
    async def get_list(
        cls,
        moves: list[BaseMove],
        *,
        session: AsyncSession,
    ) -> list[Move]:
        """Return a list of moves from the given identifiers."""
        primary_keys = [
            (move.encoding, move.from_position, move.repertoire_id) for move in moves
        ]

        statement = select(Move).where(
            tuple_(
                Move.encoding,
                Move.from_position,
                Move.repertoire_id,
            ).in_(primary_keys)
        )

        result = await session.execute(statement)
        return list(result.scalars().all())

    @classmethod
    async def get_choices(
        cls, fen: str, repertoire: Repertoire, *, session: AsyncSession
    ) -> list[Move]:
        """Return all moves for the given position."""
        position_hash = BasePosition.get_hash_from_fen(fen)

        statement = select(Move).where(
            Move.from_position == position_hash,
            Move.repertoire_id == repertoire.id,
        )

        result = await session.execute(statement)
        return list(result.scalars().all())

    @classmethod
    async def add(cls, moves: list[Move], *, session: AsyncSession) -> None:
        """Add the given moves."""
        await session.execute(
            insert(Move),
            [move.model_dump() for move in moves],
        )
        await session.commit()
