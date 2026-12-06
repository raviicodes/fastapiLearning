


from fastapi import APIRouter, Depends, Query
from sqlalchemy import text
from sqlalchemy.orm import Session
import logging

from app.deps import get_session
from app.schema.user import userRequestschema, usersResponseSchema

logger = logging.getLogger(__name__)
user_router = APIRouter(prefix="/users", tags=["users"])

@user_router.post("/register")
async def register_user(user: userRequestschema):
    return {"message": "User registered successfully", "user": user}

@user_router.get("/",response_model=usersResponseSchema|str)
async def get_users(page: int=Query(ge=1), page_size: int = Query(ge=5,le=15) , db:Session = Depends(get_session)):
   logger.info(f"Fetching users for page {page} with page size {page_size}")
   return "get_userrouter"

@user_router.get("/health")
async def health_check(db:Session = Depends(get_session)):
    try:
       result =1/0
       return {"status": "healthy"}
    except Exception as e:
        logger.exception("Health check failed")
        return {"message": e.__str__(), "status": "unhealthy"}   


