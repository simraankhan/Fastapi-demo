from fastapi_users import BaseUserManager, UUIDIDMixin
import uuid
from src.models.user_model import User
from dotenv import load_dotenv
import os
from typing import Optional
from fastapi import Request

load_dotenv()

class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):

    reset_password_token_secret_key = os.getenv('SECRET')
    verification_token_secret_key = os.getenv('SECRET')

    async def on_after_register(self, user: User, request: Optional[Request] = None):
        print(f"User {user.id} has registered.")