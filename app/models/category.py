

from sqlalchemy import Column, Integer, String, UniqueConstraint

from app.db.db import Base


class Category(Base):
    __tablename__='CATEGORY'

    id=Column(Integer,primary_key=True,autoincrement=True)
    category_name=Column(String(100),nullable=False,unique=True)
    __table_args__=(
       UniqueConstraint("category_name",name="unqiue_category"),
    )