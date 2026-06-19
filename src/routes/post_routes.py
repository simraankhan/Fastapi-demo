from fastapi import APIRouter, Depends, UploadFile, File, Form
from src.service.post_service import PostService
from src.schema.common import ResponseList, ResponseData
from src.dependencies.post_dependencies import get_post_service
from typing import Literal, Optional
from src.core.jwt import current_active_user
from src.models.user_model import User

router = APIRouter(prefix="/posts", tags=["Posts"])

@router.get("", response_model=ResponseList)
async def get_all_posts(service: PostService = Depends(get_post_service)):
    data = await service.get_all_posts()
    return ResponseList(data=data, status_code=200, total=len(data))

@router.post("", response_model=ResponseData)
async def create_post(
                        file: UploadFile = File(...), 
                        caption: str = Form(""), 
                        service: PostService = Depends(get_post_service),
                        user: User = Depends(current_active_user)
                    ) -> ResponseData:
    post = await service.create_post(file, caption, user=user)
    post_dict = {
        "id": str(post.id),
        "caption": post.caption,
        "url": post.url,
        "file_type": post.file_type,
        "file_name": post.file_name,
        "created_at": post.created_at.isoformat(),
    }
    return ResponseData(data=post_dict, status_code=201)

@router.get("/filter", response_model=ResponseList)
async def filter_post(order_by_created_at: Literal["desc","asc"] = "desc", limit: Optional[int] = None, service: PostService = Depends(get_post_service)) -> ResponseList:
    data = await service.filter_post(order_by_created_at, limit)
    return ResponseList(data=data, status_code=200, total=len(data))

@router.delete("/{post_id}", response_model=ResponseData)
async def delete_post(post_id: str, service: PostService = Depends(get_post_service)) -> ResponseData:
    await service.delete_post(post_id)
    return ResponseData(data={"message":"Post deleted successfully"}, status_code=200)