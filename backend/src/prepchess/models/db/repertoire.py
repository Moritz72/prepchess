import uuid

from sqlmodel import Field, SQLModel

from prepchess.enums import Color


class Repertoire(SQLModel, table=True):
    """Repertoire model."""

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str
    color: Color
    user_sub: str = Field(..., foreign_key="user.sub")
