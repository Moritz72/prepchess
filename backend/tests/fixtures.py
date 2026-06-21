import io
from collections.abc import AsyncGenerator

import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from prepchess.enums import Color
from prepchess.main import app
from prepchess.models.db import Repertoire
from prepchess.repos import MoveRepo
from prepchess.singletons import db_manager
from prepchess.singletons.database_manager import DatabaseManager
from prepchess.utility import PgnParser


@pytest_asyncio.fixture
async def initialized_db() -> AsyncGenerator[DatabaseManager]:
    """Handle database lifecycle."""
    await db_manager.initialize()
    yield db_manager
    await db_manager.shutdown()


@pytest_asyncio.fixture
async def repertoire(initialized_db: None) -> Repertoire:
    """Create a repertoire."""
    repertoire = Repertoire(name="My Repertoire", color=Color.BLACK, user_sub="1")

    async with db_manager.get_session() as session:
        session.add(repertoire)
        await session.commit()

    return repertoire


@pytest_asyncio.fixture
async def initialized_repertoire(repertoire: Repertoire) -> None:
    """Initialize the given repertoire with some moves."""
    content = b"1. e4 e5 (1.. c5)"
    file_io = io.StringIO(content.decode("utf-8"))
    moves = PgnParser.parse_pgn(file_io, repertoire=repertoire, moves=[])

    async with db_manager.get_session() as session:
        await MoveRepo.add(moves, session=session)
        await session.commit()


@pytest_asyncio.fixture
async def client() -> AsyncGenerator[AsyncClient]:
    """Yield an async client."""
    transport = ASGITransport(app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client
