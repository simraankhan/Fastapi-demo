from sqlalchemy.ext.asyncio import AsyncSession
from src.models.post_models import Post
from sqlalchemy import Select
import uuid

class PostRepository:
    def __init__(self, session:AsyncSession):
        self.session = session

    async def get_all_posts(self):
        return await self.session.execute(Select(Post))

    async def create_post(self, post: Post):
        self.session.add(post)
        await self.session.commit()
        await self.session.refresh(post)
        return post
    
    async def filter_post(self, select_query:Select):
        return await self.session.execute(select_query)
    
    async def get_post_by_id(self, post_id: uuid.UUID):
        return await self.session.execute(Select(Post).where(Post.id == post_id))
    
    async def delete_post(self, post: Post):
        await self.session.delete(post)
        await self.session.commit()
        return True