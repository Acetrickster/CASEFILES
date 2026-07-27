from app.database import Base
from sqlalchemy import Integer , DateTime , Column, ForeignKey, func , UniqueConstraint

class SavedCases(Base):
    __tablename__ = "saved_cases"

    id = Column(Integer, index=True , primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    case_id = Column(Integer, ForeignKey("cases.id"))
    created_at = Column(DateTime , default=func.now())


    __table_args__ = (
        UniqueConstraint("user_id", "case_id", name="uq_saved_cases_user_id_case_id"),
    )