from app.database import Base
from sqlalchemy import Integer , func , ForeignKey, Column

class CaseVotes(Base):
    __tablename__ = "case_votes"

    id = Column(Integer , index= True , primary_key=True)
    user_id = Column(Integer , ForeignKey("users.id"))
    case_id = Column(Integer , ForeignKey("cases.id"))
    direction = Column(Integer)