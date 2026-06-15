import pytest
from httpx import AsyncClient

from prepchess.models.db import Repertoire

pytestmark = pytest.mark.usefixtures("initialized_repertoire", "mock_auth")


@pytest.mark.asyncio
async def test_get_line(client: AsyncClient, repertoire: Repertoire) -> None:
    """Test line retrieval."""
    response = await client.get(f"/training/{repertoire.id}")

    assert response.status_code == 200
    assert response.json() == ["e2e4", "c7c5"]


@pytest.mark.asyncio
async def test_submit_move(client: AsyncClient, repertoire: Repertoire) -> None:
    """Test move submission."""
    fen = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1"
    data = {"fen": fen, "move": "e7e5"}

    response = await client.post(f"/training/{repertoire.id}", json=data)
    response_json = response.json()

    assert response.status_code == 200
    assert response_json["correct"]
    assert set(response_json["moves"]) == {"e7e5", "c7c5"}
