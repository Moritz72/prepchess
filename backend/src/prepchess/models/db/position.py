import ctypes
from typing import Self

import chess
import chess.polyglot
from sqlmodel import BigInteger, Field, SQLModel


def _get_hash(board: chess.Board) -> int:
    """Return the hash of the given board."""
    zobrist = chess.polyglot.zobrist_hash(board)
    return ctypes.c_int64(zobrist).value


class Position(SQLModel, table=True):
    """Position model."""

    hash: int = Field(sa_type=BigInteger, primary_key=True)
    fen: str

    @staticmethod
    def get_hash_from_fen(fen: str) -> int:
        """Return the hash for the given FEN."""
        board = chess.Board(fen)
        return _get_hash(board)

    @classmethod
    def from_board(cls, board: chess.Board) -> Self:
        """Return an instance for the given board."""
        return cls(hash=_get_hash(board), fen=board.fen())
