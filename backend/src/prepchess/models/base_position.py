import ctypes
import uuid
from typing import Self

import chess
import chess.polyglot
from sqlmodel import SQLModel


class BasePosition(SQLModel):
    """Base model for positions."""

    hash: int
    repertoire_id: uuid.UUID

    @staticmethod
    def get_hash_from_board(board: chess.Board) -> int:
        """Return the hash of the given board."""
        zobrist = chess.polyglot.zobrist_hash(board)
        return ctypes.c_int64(zobrist).value

    @staticmethod
    def get_hash_from_fen(fen: str) -> int:
        """Return the hash for the given FEN."""
        board = chess.Board(fen)
        return BasePosition.get_hash_from_board(board)

    @classmethod
    def from_data(cls, fen: str, repertoire_id: uuid.UUID) -> Self:
        """Return an instance for the given data."""
        return cls(hash=cls.get_hash_from_fen(fen), repertoire_id=repertoire_id)

    @classmethod
    def from_board(cls, *, board: chess.Board, repertoire_id: uuid.UUID) -> Self:
        """Return an instance for the given board."""
        return cls(hash=cls.get_hash_from_board(board), repertoire_id=repertoire_id)


STARTING_HASH = BasePosition.get_hash_from_fen(chess.STARTING_FEN)
