from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    """User model."""

    sub: str = Field(..., primary_key=True)
