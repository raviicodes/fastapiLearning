
from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session

from app.db.sessiondeps import get_session
from app.models.category import Category
from app.models.proudct import Product
from app.schema.product import ProuctResponse


product_router=APIRouter(prefix='/product',tags=['product'])

@product_router.get("/{id}")
async def get_productbyId(id:int=Path(ge=0),db:Session=Depends(get_session)):
    product=db.get(Product,1)
    print(product.__dict__)
    category=product.category
    print(category.__dict__,category.category_name)
    return {"message":"OK"}

