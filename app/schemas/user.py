from pydantic import BaseModel

from datetime import datetime
class UserCreate(BaseModel):
    username : str
    email : str
    password : str


class UserOut(BaseModel):
    id : int
    username : str
    email : str
    created_at : datetime

    class Config:
        from_attributes= True

class UserLogin(BaseModel):
    email : str
    password : str

class Token(BaseModel):
    access_token: str
    token_type: str