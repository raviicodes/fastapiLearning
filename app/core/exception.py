
class AppException(Exception):
    """Base class for all exceptions in the application."""

    status_code:int =500
    code:str ="INTERNAL_SERVER_ERROR"
    message:str ="Something went wrong"
    def __init__(self,message:str=None,code:str=None,status_code:int=None):
        self.message = message or self.message
        self.code = code or self.code
        self.status_code = status_code or self.status_code


class NotFoundException(AppException):

    status_code:int =404
    code:str ="NOT_FOUND"
    message:str ="Requested resource not found"

class ConflictException(AppException):

    status_code:int =409
    code:str ="CONFLICT"
    message:str ="Resource conflict occurred"

        