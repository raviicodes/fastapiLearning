

from sqlalchemy import Column, ForeignKey, Index, Integer, String
from sqlalchemy.orm import relationship

from app.db.db import Base


class Product(Base):
    __tablename__='PRODUCT'

    product_id=Column(Integer,primary_key=True,autoincrement=True)
    product_name=Column(String(100),nullable=False)
    catgory_id=Column(Integer,ForeignKey("CATEGORY.id"),nullable=False)
    category=relationship("Category")
   