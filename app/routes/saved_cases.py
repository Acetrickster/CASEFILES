from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.saved_cases import SavedCases
from app.models.cases import Cases
from app.auth.dependencies import get_current_user

router = APIRouter()

@router.post("/{case_id}/save")
def save_case(
    case_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    case = db.query(Cases).filter(Cases.id == case_id).first()
    if case is None:
        raise HTTPException(status_code=404, detail="Case not found")
    existing_save = db.query(SavedCases).filter(
        SavedCases.user_id == current_user.id,
        SavedCases.case_id == case_id
    ).first()
    if existing_save is not None:
        raise HTTPException(status_code=409, detail="Case already saved")
    new_saved_case = SavedCases(
        user_id=current_user.id,
        case_id=case_id
    )
    db.add(new_saved_case)
    db.commit()
    db.refresh(new_saved_case)

    return {"message": "Case saved successfully"}

@router.delete("/{case_id}/save")
def unsave_case(
    case_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    saved_entry = db.query(SavedCases).filter(
        SavedCases.user_id == current_user.id,
        SavedCases.case_id == case_id
    ).first()

    if saved_entry is None:
        raise HTTPException(status_code=404, detail="Saved case not found")

    db.delete(saved_entry)
    db.commit()

    return {"message": "Case unsaved successfully"}


@router.get("/saved")
def get_saved_cases(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    saved_entries = db.query(SavedCases).filter(
        SavedCases.user_id == current_user.id
    ).all()

    case_ids = [entry.case_id for entry in saved_entries]
    cases = db.query(Cases).filter(Cases.id.in_(case_ids)).all()

    return cases