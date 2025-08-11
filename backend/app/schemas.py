from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserLogin(BaseModel):
    username: str
    password: str


class UserOut(BaseModel):
    id: int
    username: str
    created_at: datetime

    class Config:
        from_attributes = True


class KeywordCreate(BaseModel):
    text: str
    active: bool = True


class KeywordUpdate(BaseModel):
    text: Optional[str] = None
    active: Optional[bool] = None


class KeywordOut(BaseModel):
    id: int
    text: str
    active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class ResponseCreate(BaseModel):
    keyword_id: int
    content: str
    active: bool = True


class ResponseUpdate(BaseModel):
    content: Optional[str] = None
    active: Optional[bool] = None


class ResponseOut(BaseModel):
    id: int
    keyword_id: int
    content: str
    active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class BotStatusOut(BaseModel):
    is_running: bool


class ReplyLogOut(BaseModel):
    id: int
    keyword_id: Optional[int]
    subreddit: Optional[str]
    post_id: Optional[str]
    comment_id: Optional[str]
    action: str
    message: str
    created_at: datetime

    class Config:
        from_attributes = True


class SettingsIn(BaseModel):
    subreddits: str
    min_delay_seconds: int
    max_delay_seconds: int
    skip_probability: float
    post_probability: float
    rate_limit_per_minute: int


class SettingsOut(SettingsIn):
    id: int
