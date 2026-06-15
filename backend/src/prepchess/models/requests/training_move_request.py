from pydantic import Field

from prepchess.models.camel_case_model import CamelCaseModel


class TrainingMoveRequest(CamelCaseModel):
    """Training move request model."""

    fen: str = Field(
        title="FEN",
        description="The FEN of the position.",
        examples=["rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"],
    )
    move: str = Field(
        title="Move",
        description="The move to be played in UCI format.",
        examples=["e2e4"],
    )
