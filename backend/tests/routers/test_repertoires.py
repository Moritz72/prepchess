import uuid
from typing import TYPE_CHECKING

import pytest
from sqlalchemy import func, select

from prepchess.models.db import Move, Repertoire
from prepchess.singletons import db_manager

if TYPE_CHECKING:
    from httpx import AsyncClient


pytestmark = pytest.mark.usefixtures("initialized_db")


@pytest.mark.asyncio
async def test_get_repertoires(client: AsyncClient, repertoire: Repertoire) -> None:
    """Test repertoire retrieval."""
    response = await client.get("/repertoires")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == repertoire.name
    assert response.json()[0]["color"] == repertoire.color


@pytest.mark.asyncio
async def test_create_repertoire(client: AsyncClient) -> None:
    """Test repertoire creation."""
    repertoire_creation = {"name": "My Repertoire", "color": True}

    response = await client.post("/repertoires", json=repertoire_creation)
    repertoire_id = uuid.UUID(response.json()["id"])

    async with db_manager.get_session() as session:
        repertoire = await session.get(Repertoire, repertoire_id)

    assert repertoire is not None
    assert repertoire.name == repertoire_creation["name"]
    assert repertoire.color == repertoire_creation["color"]


@pytest.mark.asyncio
async def test_get_repertoire_tree(
    client: AsyncClient, repertoire: Repertoire, initialized_repertoire: None
) -> None:
    """Test repertoire tree retrieval."""
    response = await client.get(f"/repertoires/{repertoire.id}/tree")

    assert response.status_code == 200
    assert response.json() == "1. e4 e5 (1... c5)"


@pytest.mark.asyncio
async def test_import_repertoire_pgn(
    client: AsyncClient, repertoire: Repertoire
) -> None:
    """Test repertoire PGN import."""
    file_content = b"1. e4 e5 (1.. c5)"

    response = await client.post(
        f"/repertoires/{repertoire.id}/import",
        files={"file": ("test.pgn", file_content, "text/plain")},
    )

    assert response.status_code == 204

    async with db_manager.get_session() as session:
        result = await session.execute(select(func.count()).select_from(Move))

    assert result.scalar() == 3
