from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.users import User
from app.models.cases import Cases
from app.schemas.user import UserProfile, UserUpdate
from app.auth.dependencies import get_current_user

router = APIRouter()


@router.get("/users/me", response_model=UserProfile)
def get_my_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cases_created = db.query(Cases).filter(Cases.creator_id == current_user.id).count()
    cases_solved = db.query(Cases).filter(
        Cases.creator_id == current_user.id,
        Cases.is_solved == True
    ).count()

    return UserProfile(
        name=current_user.name,
        username=current_user.username,
        cases_created=cases_created,
        cases_solved=cases_solved
    )


@router.get("/users/{user_id}", response_model=UserProfile)
def get_user_profile(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    cases_created = db.query(Cases).filter(Cases.creator_id == user.id).count()
    cases_solved = db.query(Cases).filter(
        Cases.creator_id == user.id,
        Cases.is_solved == True
    ).count()

    return UserProfile(
        name=user.name,
        username=user.username,
        cases_created=cases_created,
        cases_solved=cases_solved
    )


@router.patch("/users/me", response_model=UserProfile)
def update_my_profile(
    updates: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if updates.name is not None:
        current_user.name = updates.name
    if updates.username is not None:
        current_user.username = updates.username

    db.commit()
    db.refresh(current_user)

    cases_created = db.query(Cases).filter(Cases.creator_id == current_user.id).count()
    cases_solved = db.query(Cases).filter(
        Cases.creator_id == current_user.id,
        Cases.is_solved == True
    ).count()

    return UserProfile(
        name=current_user.name,
        username=current_user.username,
        cases_created=cases_created,
        cases_solved=cases_solved
    )