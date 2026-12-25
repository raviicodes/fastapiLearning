
from sqlalchemy import CheckConstraint, Column, Integer, String, UniqueConstraint

from app.db.db import Base



class User(Base):
    __tablename__='USER'

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(50),nullable=False)
    age=Column(Integer,nullable=False)
    __table_args__=(
        CheckConstraint("age>0",name="positive_age"),
        UniqueConstraint("name",name="name_unique")
    )
    