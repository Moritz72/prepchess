from typing import Self

from pydantic import Field

from prepchess.models.camel_case_model import CamelCaseModel
from prepchess.models.db import MoveStat


class MoveStatResponse(CamelCaseModel):
    """Move stat response model."""

    uci: str = Field(
        title="UCI",
        description="The move in UCI format.",
        examples=["e2e4"],
    )
    times_played: int = Field(
        title="Times Played",
        description="The number of times the move was played.",
        examples=[1],
    )
    correct: bool = Field(
        title="Correct",
        description="Whether the move is correct.",
        examples=[True, False],
    )

    @classmethod
    def from_instance(cls, move_stat: MoveStat) -> Self:
        """Return an instance for the given move stat."""
        return cls(
            uci=move_stat.uci,
            times_played=move_stat.count,
            correct=move_stat.correct,
        )
