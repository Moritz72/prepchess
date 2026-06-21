import uuid
from typing import Self

import chess
from sqlmodel import SQLModel

from prepchess.models.base_position import BasePosition


class BaseMove(SQLModel):
    """Base model for moves."""

    encoding: int
    from_position: int
    repertoire_id: uuid.UUID

    @staticmethod
    def get_encoding_from_move(move: chess.Move) -> int:
        """Encode the given move into a 16-bit integer."""
        return (move.from_square << 10) | (move.to_square << 4) | (move.promotion or 0)

    @staticmethod
    def get_encoding_from_uci(uci: str) -> int:
        """Encode the given UCI into a 16-bit integer."""
        return BaseMove.get_encoding_from_move(chess.Move.from_uci(uci))

    @classmethod
    def from_data(cls, fen: str, uci: str, repertoire_id: uuid.UUID) -> Self:
        """Return an instance from the given data."""
        return cls(
            encoding=cls.get_encoding_from_uci(uci),
            from_position=BasePosition.get_hash_from_fen(fen),
            repertoire_id=repertoire_id,
        )

    @property
    def chess_move(self) -> chess.Move:
        """Return a chess move from the given instance."""
        from_square = (self.encoding >> 10) & 0x3F
        to_square = (self.encoding >> 4) & 0x3F
        promotion = self.encoding & 0xF or None
        return chess.Move(from_square, to_square, promotion)

    @property
    def uci(self) -> str:
        """Return a UCI from the given instance."""
        return self.chess_move.uci()
