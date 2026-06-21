from pydantic import Field

from prepchess.models.camel_case_model import CamelCaseModel


class AccumulativeStatsResponse(CamelCaseModel):
    """Accumulative stats response model."""

    times_played: int = Field(
        0,
        title="Times Played",
        description="The number of times the position was played.",
        examples=[1],
    )
    times_correct: int = Field(
        0,
        title="Times Correct",
        description="The number of times a correct move was played.",
        examples=[1],
    )
    times_incorrect: int = Field(
        0,
        title="Times Incorrect",
        description="The number of times an incorrect move was played.",
        examples=[0],
    )
