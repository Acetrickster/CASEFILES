from app.database import Base
from sqlalchemy import Integer , String , DateTime , func , Column , ForeignKey

class CaseImage(Base):
    __tablename__ = "case_images"

    id = Column(Integer , index=True , primary_key= True)
    case_id = Column(Integer , ForeignKey("cases.id"))
    image_url = Column(String)
    created_at = Column(DateTime , default=func.now())
