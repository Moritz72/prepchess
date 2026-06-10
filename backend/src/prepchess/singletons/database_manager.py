from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlmodel import SQLModel

from prepchess import config


class DatabaseManager:
    """Asynchronous database manager for creating engines and sessions."""

    def __init__(self) -> None:
        """Initialize the instance."""
        self.database_uri: str = str(config.database_uri)
        self.engine: AsyncEngine | None = None
        self.session_maker: async_sessionmaker[AsyncSession] | None = None

    async def initialize(self) -> None:
        """Set up the database engine and session maker and create all tables."""
        self.engine = create_async_engine(self.database_uri, echo=False)
        self.session_maker = async_sessionmaker(self.engine, expire_on_commit=False)

        async with self.engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)

    async def shutdown(self) -> None:
        """Clean up database resources."""
        if self.engine is not None:
            await self.engine.dispose()
            self.engine = None
            self.session_maker = None

    def get_session(self) -> AsyncSession:
        """Return a session for the database."""
        if self.session_maker is None:
            error_message = "Database not initialized"
            raise RuntimeError(error_message)
        return self.session_maker()
