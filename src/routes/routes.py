from fastapi import APIRouter

from src.routes import post_routes
from src.routes import user_routes

api_router = APIRouter()

api_router.include_router(post_routes.router)
api_router.include_router(user_routes.router)