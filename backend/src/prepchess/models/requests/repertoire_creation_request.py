from pydantic import Field

from prepchess.enums import Color
from prepchess.models.camel_case_model import CamelCaseModel


class RepertoireCreationRequest(CamelCaseModel):
    """Repertoire creation request model."""

    name: str = Field(
        title="Name",
        description="The name of the repertoire.",
        examples=["My Repertoire"],
    )
    color: Color = Field(
        title="Color",
        description="The piece color for the repertoire.",
        examples=[Color.WHITE, Color.BLACK],
    )
