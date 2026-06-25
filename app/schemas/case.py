from pydantic import BaseModel 

from datetime import datetime

class CaseCreate(BaseModel):
    title : str
    body_text : str


class CaseOut(BaseModel):
    id: int
    title: str
    body_text: str
    creator_id: int
    created_date: datetime
    is_solved: bool
    solved_reply_id: int | None
    class Config:
        from_attributes = True