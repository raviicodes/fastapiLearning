
from pydantic import BaseModel


class ProuctResponse(BaseModel):
    product_id:int
    product_name:str
    product_category:str
    category_id:int

    