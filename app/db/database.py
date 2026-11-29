
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DATA_BASE_URL = "postgresql+psycopg://postgres:Postgres123@localhost:5432/knowledgehub"

engine = create_engine (DATA_BASE_URL,echo=True,pool_pre_ping=True)
sessionLocal= sessionmaker(bind=engine,autoflush=False,expire_on_commit=False)


def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

    