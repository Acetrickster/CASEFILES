from fastapi import APIRouter , Depends , HTTPException
from typing import cast
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.users import User 
from app.schemas.user import UserCreate , UserOut , Token , UserLogin
from app.auth.hashing import verify_password , hash_password 
from app.auth.jwt_handler import create_access_token

router = APIRouter()

@router.post("/register" , response_model=UserOut)
def register(user_data: UserCreate , db: Session= Depends(get_db)):
    existing = db.query(User).filter(User.email == user_data.email).first()
    if existing:
        raise HTTPException(status_code=400 , detail="already registered")
    
    new_user = User(
        username = user_data.username,
        email = user_data.email,
        password_hash = hash_password(user_data.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login", response_model=Token)
def login(credentials: UserLogin , db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == credentials.email).first()
    if not user or not verify_password(credentials.password , cast(str, user.password_hash)):
        raise HTTPException(status_code=401 , detail="incorrect email or password")
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}
    