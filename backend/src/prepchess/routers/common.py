import uuid
from typing import Annotated

from fastapi import Path, Query

RepertoireId = Annotated[
    uuid.UUID,
    Path(
        title="Repertoire ID",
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
