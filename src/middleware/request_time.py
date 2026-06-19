import time

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(
        self,
        request: Request,
        call_next
    ):
        start = time.perf_counter()

        response = await call_next(request)

        duration = time.perf_counter() - start
        print("Request time:")
        print(
            f"{request.method} "
            f"{request.url.path} "
            f"{duration:.4f}s"
        )

        return response