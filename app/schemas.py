from pydantic import BaseModel
from fastapi_users import schemas
import uuid
from datetime import datetime

class PostCreate(BaseModel):
    caption: str
    file_name: str
    url: str
    file_type: str

class PostResponse(BaseModel):
    id: uuid.UUID
    caption: str
    file_name: str
    url: str
    file_type: str
    created_at: datetime

class UserRead(schemas.BaseUser[uuid.UUID]):
    pass

class UserCreate(schemas.BaseUserCreate):
    pass

class UserUpdate(schemas.BaseUserUpdate):
    pass