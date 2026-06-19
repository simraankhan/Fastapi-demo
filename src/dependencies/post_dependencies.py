from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

from src.core.database import get_db
from src.repositories.post_repository import PostRepository
from src.service.post_service import PostService

def get_post_repository(
    db: AsyncSession = Depends(get_db)
):
    return PostRepository(db)

def get_post_service(
    repo: PostRepository = Depends(get_post_repository)
):
    return PostService(repo)