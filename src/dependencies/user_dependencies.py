from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from fastapi_users.db import SQLAlchemyUserDatabase
from src.models.user_manager_model import UserManager

from src.core.database import get_db
from src.models.user_model import User

def get_user_db(session: AsyncSession = Depends(get_db)):
    yield SQLAlchemyUserDatabase(session, User)

async def get_user_manager(user_db:SQLAlchemyUserDatabase = Depends(get_user_db)):
    yield UserManager(user_db)