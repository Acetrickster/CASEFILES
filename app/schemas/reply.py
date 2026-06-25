from pydantic import BaseModel
from datetime import datetime

class ReplyCreate(BaseModel):
    text: str
    parent_reply_id: int | None

class ReplyOut(BaseModel):
    id: int
    text: str
    case_id: int
    creator_id: int
    reply_time: datetime
    parent_reply_id: int | None

    class Config:
        from_attributes = True
