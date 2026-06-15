import uuid
from typing import Self

from pydantic import Field

from prepchess.enums import Color
from prepchess.models.camel_case_model import CamelCaseModel
from prepchess.models.db import Repertoire


class RepertoireResponse(CamelCaseModel):
    """Repertoire response model."""

    id: uuid.UUID = Field(
        title="ID",
        description="The ID of the repertoire.",
        examples=["e41f6299-eb26-48ad-8127-93b68e36cf44"],
    )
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

    @classmethod
    def from_repertoire(cls, repertoire: Repertoire) -> Self:
        """Return an instance for the given repertoire."""
        return cls(id=repertoire.id, name=repertoire.name, color=repertoire.color)
