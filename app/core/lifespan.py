


from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import proudct,category,users

from app.db.db import Base


async def lifespan(app: "FastAPI"):
    """Lifespan function for FastAPI application.

    Args:
        app (FastAPI): The FastAPI application instance.
        """
    settings = app.state.settings
    engine = create_engine(
        str(settings.database_url),
        pool_size=settings.db_pool_size,
        max_overflow=settings.db_max_overflow,
        pool_pre_ping=True,
    )
    app.state.engine = engine
    app.state.session_factory = sessionmaker(bind=engine,expire_on_commit=False)
    print(Base.metadata.tables.keys())
    Base.metadata.schema='APP_CATALOG'
    Base.metadata.create_all(bind=engine)
    yield

    engine.dispose()


