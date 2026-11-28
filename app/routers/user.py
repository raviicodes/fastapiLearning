
from fastapi import APIRouter


user_router = APIRouter(prefix="/users", tags=["users"])

@user_router.get("/{user_name}")
async def hello_user(user_name:str):
    return {"message": f"Hello, {user_name}!"}