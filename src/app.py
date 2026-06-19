from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.core.database import create_db_and_tables
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from src.middleware.request_time import LoggingMiddleware

from src.routes.routes import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


# App
app = FastAPI(lifespan=lifespan)

# Middlewares
app.add_middleware(LoggingMiddleware)

# Routers
app.include_router(api_router, prefix="/api/v1")

# Global Exceptions Handler
@app.exception_handler(ValueError)
async def value_error_handler(
    request: Request,
    exc: ValueError
):
    return JSONResponse(
        status_code=400,
        content={
            "message": str(exc)
        }
    )
