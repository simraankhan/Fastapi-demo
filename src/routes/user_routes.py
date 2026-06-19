from fastapi import APIRouter
from src.core.jwt import fastapi_user, auth_backend
from src.schema.user_schema import UserCreate, UserRead, UserUpdate

router = APIRouter()

router.include_router(fastapi_user.get_auth_router(auth_backend), prefix="/auth/jwt", tags=["auth"])
router.include_router(fastapi_user.get_register_router(UserRead, UserCreate), prefix="/auth", tags=["auth"])
router.include_router(fastapi_user.get_verify_router(UserRead), prefix="/auth", tags=["auth"])
router.include_router(fastapi_user.get_users_router(UserRead, UserUpdate), prefix="/users", tags=["users"])