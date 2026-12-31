


from fastapi import APIRouter, Depends, Query
from sqlalchemy import text
from sqlalchemy.orm import Session
import logging

from app.core.exception import ConflictException, NotFoundException
from app.db.sessiondeps import get_session
from app.schema.user import userRequestschema, usersResponseSchema

logger = logging.getLogger(__name__)
user_router = APIRouter(prefix="/users", tags=["users"])
data =[{"id":1,"name":"Ravikant"},{ "id":2,"name":"John"},{ "id":3,"name":"Doe"}]
@user_router.post("/register")
async def register_user(user: userRequestschema):
    return {"message": "User registered successfully", "user": user}

def find_user(user_id:int):
    for user in data:
        if user["id"]==user_id:
            return user
    return None
@user_router.get("",response_model=usersResponseSchema|str)
async def get_users(page: int=Query(ge=1), page_size: int = Query(ge=5,le=15) , db:Session = Depends(get_session)):
   logger.info(f"Fetching users for page {page} with page size {page_size}")
   return "get_userrouter"

@user_router.get("/health")
async def health_check(db:Session = Depends(get_session)):
    print("hii;lks;lkds;ls")
    logger.info("Inside health check")
    return {"status": "healthy"}  

@user_router.get("/{id}")
async def get_user_by_id(id:int, db:Session=Depends(get_session)):
    logger.info(f"Fetching user with ID: {id}")
    user =find_user(id)
    if user is None:
        raise ConflictException(f"User with Id {id} not found")
    return {"message": "OK", "data": user}

