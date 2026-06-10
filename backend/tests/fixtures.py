from typing import TYPE_CHECKING

import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from prepchess.main import app
from prepchess.singletons import db_manager

if TYPE_CHECKING:
    from collections.abc import AsyncGenerator

    from prepchess.singletons.database_manager import DatabaseManager


@pytest_asyncio.fixture
async def initialized_db() -> AsyncGenerator[DatabaseManager]:
    """Handle database lifecycle."""
    db_manager.database_uri = "sqlite+aiosqlite:///:memory:"
    await db_manager.initialize()
    yield db_manager
    await db_manager.shutdown()


@pytest_asyncio.fixture
async def client() -> AsyncGenerator[AsyncClient]:
    """Yield an async client."""
    transport = ASGITransport(app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client
