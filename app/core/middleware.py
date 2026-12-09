

import logging
import time

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
logger = logging.getLogger(__name__)
class TimeLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time =time.perf_counter()
        result = await call_next(request)
        logger.info(
            "%s%s | time:%.4fs",
            request.method,request.url.path,time.perf_counter()-start_time
            )
        return result
