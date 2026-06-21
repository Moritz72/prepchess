import logging
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from prepchess import config
from prepchess.routers import routers
from prepchess.singletons import db_manager

if TYPE_CHECKING:
    from collections.abc import AsyncIterator


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Handle startup and shutdown events."""
    logger = logging.getLogger(__name__)
    logger.info("Starting up application")

    await db_manager.initialize()

    yield

    logger.info("Shutting down application")
    await db_manager.shutdown()


app = FastAPI(
    title="prepchess",
    lifespan=lifespan,
    swagger_ui_parameters={"persistAuthorization": True},
)

if config.frontend_url is not None:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(config.frontend_url).strip("/")],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

for router in routers:
    app.include_router(router)
