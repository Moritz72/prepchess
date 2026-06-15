import chess
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select, text

from prepchess.models.db import Move, Position, Repertoire

MOVE_CHAIN_QUERY = """
    WITH RECURSIVE move_chain AS (
        SELECT
            m.encoding,
            m.uci,
            m.from_position,
            m.to_position,
            m.repertoire_id,
            1 AS depth
        FROM move m
        WHERE
            m.encoding = :encoding
            AND m.from_position = :from_position
            AND m.repertoire_id = :repertoire_id

        UNION ALL

        SELECT
            m.encoding,
            m.uci,
            m.from_position,
            m.to_position,
            m.repertoire_id,
            mc.depth + 1 AS depth
        FROM move m
        JOIN
            move_chain mc ON m.to_position = mc.from_position
        WHERE
            m.to_position != :position_hash
            AND m.repertoire_id = :repertoire_id
    )
    SELECT encoding, uci, from_position, to_position, repertoire_id
    FROM move_chain
    ORDER BY depth DESC
"""


class MoveRepo:
    """Repo for moves."""

    @classmethod
    async def get_list(
        cls, fen: str, repertoire: Repertoire, *, session: AsyncSession
    ) -> list[Move]:
        """Return all moves for the given position."""
        position_hash = Position.get_hash_from_fen(fen)

        statement = select(Move).where(
            Move.from_position == position_hash,
            Move.repertoire_id == repertoire.id,
        )

        result = await session.execute(statement)
        return list(result.scalars().all())

    @classmethod
    async def get_line(
        cls, move: Move, fen: str = chess.STARTING_FEN, *, session: AsyncSession
    ) -> list[Move]:
        """Return the full line starting from the given FEN to the given move."""
        params = {
            "encoding": move.encoding,
            "from_position": move.from_position,
            "repertoire_id": move.repertoire_id.hex,
            "position_hash": Position.get_hash_from_fen(fen),
        }
        result = await session.execute(text(MOVE_CHAIN_QUERY), params)

        return [
            Move(
                encoding=row.encoding,
                uci=row.uci,
                from_position=row.from_position,
                to_position=row.to_position,
                repertoire_id=row.repertoire_id,
            )
            for row in result
        ]

    @classmethod
    async def add(cls, moves: list[Move], *, session: AsyncSession) -> None:
        """Add the given moves."""
        index_elements = ["encoding", "from_position", "repertoire_id"]
        await session.execute(
            pg_insert(Move)
            .values([move.model_dump() for move in moves])
            .on_conflict_do_nothing(index_elements=index_elements)
        )
        await session.commit()
