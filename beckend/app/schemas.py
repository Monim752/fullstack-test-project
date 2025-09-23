from pydantic import BaseModel, HttpUrl
from typing import List, Optional
from datetime import datetime


class PostCreate(BaseModel):
    content: str
    image_url: HttpUrl
    platforms: List[str]
    scheduled_time: datetime


class PostOut(BaseModel):
    id: int
    content: str
    image_url: HttpUrl
    platforms: str
    scheduled_time: datetime
    status: str

    class Config:
        orm_mode = True


class Config:
    orm_mode = True

class HashtagSuggestion(BaseModel):
    hashtags: List[str]
    best_time: datetime