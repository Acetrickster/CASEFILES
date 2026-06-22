from app.database import Base
from sqlalchemy import Integer , DateTime , Column, ForeignKey, func

class SavedCases(Base):
    __tablename__ = "saved_cases"

    id = Column(Integer, index=True , primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    case_id = Column(Integer, ForeignKey("cases.id"))
    created_at = Column(DateTime , default=func.now())