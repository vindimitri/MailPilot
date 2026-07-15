from contextlib import asynccontextmanager

from fastapi import FastAPI

from mailpilot.api.routes.health import router as health_router
from mailpilot.config.settings import get_settings
from mailpilot.core.logging import configure_logging
from mailpilot.services.container import build_container


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    configure_logging(settings.log_level)
    app.state.container = build_container(settings)
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.include_router(health_router, tags=["health"])
    return app
