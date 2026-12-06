import logging

from fastapi import APIRouter, FastAPI

from app.core.config import Settings
from app.core.lifespan import lifespan
from app.routers.user import user_router


def create_app()->FastAPI:
    settings= Settings()
    logging.basicConfig(level=settings.log_level, format ="%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    app = FastAPI(title="PULSEDESK",lifespan=lifespan)
    app.state.settings=settings
    app.include_router(user_router)
    return app

app =create_app()

