"""FastAPI application factory and lifecycle management."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from agentic_reliability.api.health import router as health_router
from agentic_reliability.config import Settings
from agentic_reliability.db.connection import create_database_engine
from agentic_reliability.logging_config import configure_logging

logger = logging.getLogger(__name__)


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create a configured application instance."""
    app_settings = settings or Settings()
    configure_logging(app_settings)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.database_engine = create_database_engine(app_settings.database_url)
        try:
            yield
        finally:
            app.state.database_engine.dispose()

    app = FastAPI(title=app_settings.app_name, lifespan=lifespan)
    app.include_router(health_router)

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, error: Exception) -> JSONResponse:
        logger.exception("Unhandled application error", exc_info=error)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    return app
