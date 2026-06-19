from fastapi_users.db import SQLAlchemyUserDatabase, SQLAlchemyBaseUserTableUUID 
from sqlalchemy.orm import relationship
from src.models.base_model import BaseModel

class User(SQLAlchemyBaseUserTableUUID, BaseModel):

    __tablename__ = "users"

    posts = relationship("Post", back_populates="user")