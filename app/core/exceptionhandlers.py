import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exception import AppException
from app.schema.error import ErrorBody, ErrorResponse
def _error_response(status_code:int,message:str,code:str,details=None):
     body=ErrorResponse(error=ErrorBody(message=message,code=code,details=details))
     return JSONResponse(status_code=status_code,content=body.model_dump(mode="json"));


def register_exception_handlers(app:FastAPI)->None:
    app.add_exception_handler(AppException, handle_app_exception)


def handle_app_exception(request:Request,exc: AppException):
    logging.error(f"Application error occurred: {exc}")
    return _error_response(status_code=exc.status_code,message=exc.message,code=exc.code,details=None)