from app.database import Base
from sqlalchemy import Column , Integer, String, DateTime
from sqlalchemy import func

class User(Base):
    __tablename__ = "users"
    id = Column(Integer , index = True, primary_key=True )

    username = Column(String, unique=True)
    email = Column(String, unique=True)
    password_hash = Column(String)
    created_at = Column(DateTime, default = func.now())
    