from app.database import Base
from sqlalchemy import String , Integer , DateTime, Column, Boolean, ForeignKey
from sqlalchemy import func

class Cases(Base):
    __tablename__ = "cases"

    id = Column(Integer, index=True, primary_key=True)
    creator_id = Column(Integer , ForeignKey("users.id") , index=True)
    created_date = Column(DateTime , default=func.now())
    title = Column(String)
    body_text = Column(String)
    updated_at = Column(DateTime, default=func.now())
    is_solved = Column(Boolean , default=False)
    solved_reply_id = Column(Integer, ForeignKey("replies.id") , nullable=True)

    