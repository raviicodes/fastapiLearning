
from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schema.user import userRequestschema, usersResponseSchema



user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.get("/{user_name}")
async def hello_user(user_name:str):
    return {"message": f"Hello, {user_name}!"}

@user_router.post("/register")
async def register_user(user: userRequestschema):
    return {"message": "User registered successfully", "user": user}

@user_router.get("/",response_model=usersResponseSchema|str)
async def get_users(page: Annotated[int, Query(ge=1, le=3)], page_size: Annotated[int, Query(ge=5,le=15)]= 5 , db:Session= Depends(get_db)):
   print(db," session printend")
   return "get_userrouter"



