
from pydantic import BaseModel


class ProuctDetails(BaseModel):
    product_id:int
    product_name:str
    category:str|None=None
    category_id:int

class ProductResponse(BaseModel):
    message:str="OK"
    data:list[ProuctDetails]
    total_pages:int
    total_product:int