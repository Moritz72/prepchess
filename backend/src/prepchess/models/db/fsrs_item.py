import uuid
from datetime import datetime
from typing import Self

import fsrs
from sqlmodel import BigInteger, Field, ForeignKeyConstraint, SmallInteger, SQLModel

from prepchess.models.base_move import BaseMove


class FsrsItem(SQLModel, table=True):
    """FSRS item model."""

    state: fsrs.State = Field(fsrs.State.Learning, sa_type=SmallInteger)
    step: int | None = Field(None, sa_type=SmallInteger)
    stability: float | None = None
    difficulty: float | None = None
    due: datetime | None = None
    last_review: datetime | None = None
    encoding: int = Field(
        sa_type=SmallInteger, primary_key=True, foreign_key="move.encoding"
    )
    from_position: int = Field(
        sa_type=BigInteger, primary_key=True, foreign_key="move.from_position"
    )
    repertoire_id: uuid.UUID = Field(..., primary_key=True, foreign_key="repertoire.id")

    __table_args__ = (
        ForeignKeyConstraint(
            ["encoding", "from_position"],
            ["move.encoding", "move.from_position"],
            ondelete="CASCADE",
        ),
    )

    @classmethod
    def from_move(cls, *, move: BaseMove) -> Self:
        """Return an instance for the given move."""
        return cls(
            encoding=move.encoding,
            from_position=move.from_position,
            repertoire_id=move.repertoire_id,
        )

    @property
    def card(self) -> fsrs.Card:
        """Return the FSRS card."""
        return fsrs.Card(
            state=self.state,
            step=self.step,
            stability=self.stability,
            difficulty=self.difficulty,
            due=self.due,
            last_review=self.last_review,
        )

    def update(self, card: fsrs.Card) -> None:
        """Update the given instance based on the given card."""
        self.state = card.state
        self.step = card.step
        self.stability = card.stability
        self.difficulty = card.difficulty
        self.due = card.due
        self.last_review = card.last_review
