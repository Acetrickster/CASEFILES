from app.database import Base
from sqlalchemy import Integer , String , Column, ForeignKey, func , DateTime
#from sqlalchemy.sql import func

class Reply(Base):
    __tablename__ = "replies"

    id = Column(Integer, index=True , primary_key=True)
    creator_id = Column(Integer, ForeignKey("users.id"))
    case_id = Column(Integer, ForeignKey("cases.id"))
    text = Column(String)
    parent_reply_id = Column(Integer , ForeignKey("replies.id"),index=True, nullable=True)
    reply_time = Column(DateTime, default=func.now())
