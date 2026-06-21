import uuid

from sqlmodel import BigInteger, Field, SmallInteger

from prepchess.models.base_move import BaseMove


class Move(BaseMove, table=True):
    """Move model."""

    encoding: int = Field(sa_type=SmallInteger, primary_key=True)
    from_position: int = Field(sa_type=BigInteger, primary_key=True)
    to_position: int = Field(sa_type=BigInteger)
    san: str
    rank: int = Field(sa_type=SmallInteger)
    repertoire_id: uuid.UUID = Field(
        primary_key=True, foreign_key="repertoire.id", ondelete="CASCADE"
    )
