from app.database import Base
from sqlalchemy import Integer , ForeignKey , Column

class ReplyVotes(Base):
    __tablename__ = "reply_votes"

    id = Column(Integer , index = True, primary_key=True)
    user_id = Column(Integer , ForeignKey("users.id"))
    reply_id = Column(Integer , ForeignKey("replies.id"))
    direction = Column(Integer)