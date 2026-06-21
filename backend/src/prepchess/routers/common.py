import uuid
from typing import Annotated

from fastapi import Depends, HTTPException, Path, Query, status

from prepchess.authorization import VerifiedUser
from prepchess.models.db import Repertoire
from prepchess.singletons import db_manager

RepertoireId = Annotated[
    uuid.UUID,
    Path(
        title="Repertoire ID",
        alias="repertoireId",
        description="The ID of the Repertoire.",
        examples=["53e79346-c430-4f99-87ef-a5a2afb94a0b"],
    ),
]
Fen = Annotated[
    str,
    Query(
        title="FEN",
        description="The FEN of the position.",
        examples=["rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"],
    ),
]


async def get_verified_repertoire(
    repertoire_id: RepertoireId, user: VerifiedUser
) -> Repertoire:
    """Ensure the given user is allowed to access the given repertoire."""
    async with db_manager.get_session() as session:
        repertoire = await session.get(Repertoire, repertoire_id)

    if repertoire is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Repertoire not found"
        )

    if repertoire.user_sub != user.sub:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No permission for this repertoire",
        )

    return repertoire


VerifiedRepertoire = Annotated[Repertoire, Depends(get_verified_repertoire)]
