


from typing import Optional

from pydantic import BaseModel, ConfigDict


class userRequestschema(BaseModel):
    id: Optional[int] = None
    username: str
    email: str
    age: int
    model_config =  ConfigDict(extra="ignore")  # Forbid extra fields


class usersResponseSchema(BaseModel):
    message: str= "User retrieved successfully"
    users: list[userRequestschema]
    total_pages: int
    total_users: int
    current_page: int