
from sqlalchemy import Column, Integer, String

from app.db.db import Base


class User(Base):
    __tablename__='USER'

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(50),nullable=False)