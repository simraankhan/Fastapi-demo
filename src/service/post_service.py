from src.repositories.post_repository import PostRepository
from fastapi import UploadFile, File, Form, HTTPException
import os
import shutil
import tempfile
from src.utils.image_kit import image_kit
from src.models.post_models import Post
from typing import Literal, Optional
from sqlalchemy import Select
import uuid
from src.models.user_model import User

class PostService:
    def __init__(self, repo: PostRepository):
        self.repo = repo

    async def get_all_posts(self) -> list[dict]:
        results = await self.repo.get_all_posts()
        post_data = [row[0] for row in results.all()]
        post_data:list[dict] = list(map(
            lambda post: {
                "id": str(post.id),
                "caption": post.caption,
                "url": post.url,
                "file_type": post.file_type,
                "file_name": post.file_name,
                "created_at": post.created_at.isoformat()
            }, post_data
        ))
        return post_data
    
    async def create_post(self, user: User, file: UploadFile = File(...), caption: str = Form("")):
        temp_file_path = None
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
                temp_file_path = temp_file.name
                shutil.copyfileobj(file.file, temp_file)
            
            upload_file_result = image_kit.files.upload(
                file=open(temp_file_path, "rb"),
                file_name=file.filename,
                use_unique_file_name=True,
                tags=["backend-upload"],
            )
            if upload_file_result.file_id is not None:
                post = Post(
                    caption=caption,
                    url=upload_file_result.url,
                    file_type=upload_file_result.file_type,
                    file_name=upload_file_result.name,
                    user_id=user.id
                )
                new_Post = await self.repo.create_post(post)
                return new_Post
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
        finally:
            if temp_file_path and os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
            file.file.close()

    
    async def filter_post(self, order_by_created_at: Literal["desc","asc"] = "desc", limit: Optional[int] = None) -> list[dict]:
        select_query = None
        if order_by_created_at:
            if order_by_created_at == "desc":
                select_query = Select(Post).order_by(Post.created_at.desc())
            else:
                select_query = Select(Post).order_by(Post.created_at.asc())
        
        if limit:
            select_query = Select(Post).limit(limit)
    
        results = await self.repo.filter_post(select_query)
        post_data = [row[0] for row in results.all()]
        post_data:list[dict] = list(map(
            lambda post: {
                "id": str(post.id),
                "caption": post.caption,
                "url": post.url,
                "file_type": post.file_type,
                "file_name": post.file_name,
                "created_at": post.created_at.isoformat()
            }, post_data
        ))
        return post_data
    
    async def delete_post(self, post_id: str):
        post_uuid = uuid.UUID(post_id)
        try:
            post_result = await self.repo.get_post_by_id(post_uuid)
            post = post_result.scalars().first()
            if not post:
                raise HTTPException(status_code=404, detail="Post not found")
            return await self.repo.delete_post(post)
        except HTTPException as e:
            raise HTTPException(status_code=404, detail="Post not found")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))