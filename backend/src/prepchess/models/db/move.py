import uuid
from typing import Self

import chess
from sqlmodel import BigInteger, Field, SmallInteger, SQLModel

from prepchess.models.db.position import Position


class Move(SQLModel, table=True):
    """Move model."""

    encoding: int = Field(sa_type=SmallInteger, primary_key=True)
    uci: str
    ply: int = Field(sa_type=SmallInteger)
    from_position: int = Field(
        sa_type=BigInteger, primary_key=True, foreign_key="position.hash"
    )
    to_position: int = Field(sa_type=BigInteger, foreign_key="position.hash")
    repertoire_id: uuid.UUID = Field(primary_key=True, foreign_key="repertoire.id")

    @staticmethod
    def get_encoding_from_move(move: chess.Move) -> int:
        """Encode the given move into a 16-bit integer."""
        return move.from_square | (move.to_square << 6) | ((move.promotion or 0) << 12)

    @classmethod
    def from_positions(
        cls,
        from_position: Position,
        to_position: Position,
        move: chess.Move,
        ply: int,
        repertoire_id: uuid.UUID,
    ) -> Self:
        """Return an instance for the given positions and move."""
        return cls(
            encoding=cls.get_encoding_from_move(move),
            uci=move.uci(),
            ply=ply,
            from_position=from_position.hash,
            to_position=to_position.hash,
            repertoire_id=repertoire_id,
        )
