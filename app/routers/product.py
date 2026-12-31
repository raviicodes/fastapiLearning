
import logging

from fastapi import APIRouter, Depends, Path, Query
from sqlalchemy import Select, func
from sqlalchemy.orm import Session

from app.db.sessiondeps import get_session
from app.models.category import Category
from app.models.proudct import Product
from app.schema.product import ProductResponse

logger=logging.getLogger(__name__)

product_router=APIRouter(prefix='/products',tags=['product'])
@product_router.get(
        "/",
        name="GET_PRODUCTS",
        description="endpoint to fetch the product details",
        response_model=ProductResponse
        )
async def get_productbyId(
    search_term:str,
    page:int=Query(1,ge=1,),
    page_size:int=Query(10,ge=10),
    db:Session=Depends(get_session)
    ):

    offset=(page-1)*page_size
    base_query=Select(
            Product.product_id.label("product_id"),
            Product.catgory_id.label("category_id"),
            Product.product_name.label("product_name"),
            Category.category_name.label("category")
        ).join(Category,Product.catgory_id==Category.id).offset(offset).limit(page_size)
    products=db.execute(base_query).mappings().all()
    count_query=Select(func.Count()).select_from(Product)
    count_res=db.execute(count_query).scalars().first()
    total_pages=count_res//page_size
    print(count_res)
    return ProductResponse(message="OK",data=products,total_pages=total_pages,total_product=count_res)


