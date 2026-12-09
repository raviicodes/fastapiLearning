



from pydantic import BaseModel


class ErrorBody(BaseModel):
    message: str
    code: str
    details: dict | list[dict] | None=None

class ErrorResponse(BaseModel):
    error: ErrorBody