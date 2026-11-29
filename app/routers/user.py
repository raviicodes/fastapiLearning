
from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Query

from app.schema.user import userRequestschema, usersResponseSchema
from app.db.user import users


user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.get("/{user_name}")
async def hello_user(user_name:str):
    return {"message": f"Hello, {user_name}!"}

@user_router.post("/register")
async def register_user(user: userRequestschema):
    return {"message": "User registered successfully", "user": user}

@user_router.get("/",response_model=usersResponseSchema)
async def get_users(page: Annotated[int, Query(ge=1, le=3)], page_size: Annotated[int, Query(ge=5,le=15)]= 5 ):
    start_index= (page-1)*page_size
    end_index= start_index+page_size-1
    total_pages = (len(users)+page_size-1)//page_size
    total_users =len(users)
    return {"message": "User retrived succesfully", "users": users[start_index:end_index+1], "total_pages": total_pages,"total_users":total_users,"current_page": page}




