from fastapi import APIRouter, FastAPI
from app.routers.user import user_router
app = FastAPI()


app.include_router(user_router)

@app.get("/hello")
async def read_hello():
    return {"message": "Hello, world!"}

