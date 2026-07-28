from pydantic import BaseModel , config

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

class UserProfile(BaseModel):
    name: str
    username: str
    cases_created: int
    cases_solved: int

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    name: str | None = None
    username: str | None = None