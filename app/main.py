import logging

from fastapi import APIRouter, FastAPI

from app.core.config import Settings
from app.core.exceptionhandlers import register_exception_handlers
from app.core.lifespan import lifespan
from app.core.log_config import setup_logging
from app.core.middleware import TimeLoggingMiddleware
from app.routers.user import user_router
from app.routers.product import product_router


def create_app()->FastAPI:
    settings= Settings()
    # logging.basicConfig(level=settings.log_level, format ="%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    setup_logging(settings.log_level)
    app = FastAPI(title="PULSEDESK",lifespan=lifespan)
    app.state.settings=settings
    app.include_router(user_router)
    app.include_router(product_router)
    app.add_middleware(TimeLoggingMiddleware)
    register_exception_handlers(app)
    return app

app =create_app()

