import uuid
from typing import Self

from sqlmodel import BigInteger, Field, SmallInteger

from prepchess.models.base_move import BaseMove


class MoveStat(BaseMove, table=True):
    """Move stat model."""

    encoding: int = Field(sa_type=SmallInteger, primary_key=True)
    from_position: int = Field(sa_type=BigInteger, primary_key=True)
    count: int = Field(sa_type=SmallInteger)
    correct: bool
    repertoire_id: uuid.UUID = Field(
        primary_key=True, foreign_key="repertoire.id", ondelete="CASCADE"
    )

    @classmethod
    def from_move(cls, *, move: BaseMove, correct: bool) -> Self:
        """Return an instance for the given move."""
        return cls(
            encoding=move.encoding,
            count=0,
            correct=correct,
            from_position=move.from_position,
            repertoire_id=move.repertoire_id,
        )
