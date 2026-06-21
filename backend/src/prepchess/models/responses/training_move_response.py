from pydantic import Field

from prepchess.models.camel_case_model import CamelCaseModel


class TrainingMoveResponse(CamelCaseModel):
    """Training move response model."""

    correct: bool = Field(
        title="Correct",
        description="Whether the chosen move was correct.",
        examples=[True, False],
    )
    ucis: list[str] = Field(
        title="UCIs",
        description="The correct moves in UCI format.",
        examples=[["e2e4", "d2d4"]],
    )
