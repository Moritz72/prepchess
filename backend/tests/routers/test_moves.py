import pytest
from httpx import AsyncClient

from prepchess.models.db import Repertoire

pytestmark = pytest.mark.usefixtures("initialized_db", "mock_auth")


@pytest.mark.asyncio
async def test_get_move_list(
    client: AsyncClient, repertoire: Repertoire, initialized_repertoire: None
) -> None:
    """Test move list retrieval."""
    fen = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1"
    response = await client.get(f"/moves/{repertoire.id}", params={"fen": fen})

    assert response.status_code == 200
    assert set(response.json()) == {"e7e5", "c7c5"}
