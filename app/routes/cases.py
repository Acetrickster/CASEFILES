from fastapi import APIRouter , HTTPException  , Depends
from sqlalchemy.orm import Session 
from app.schemas.case import CaseOut , CaseCreate
from app.auth.dependencies import get_current_user
from app.database import get_db
from app.models.users import User
from app.models.cases import Cases 
router = APIRouter()

@router.post("/cases" ,response_model=CaseOut)
def create_case(case_data: CaseCreate , db: Session = Depends(get_db) , current_user: User = Depends(get_current_user)):
    new_case = Cases(
        title = case_data.title,
        body_text = case_data.body_text,
        creator_id = current_user.id
    )
    db.add(new_case)
    db.commit()
    db.refresh(new_case)
    return new_case


@router.get("/cases", response_model=list[CaseOut])
def list_cases(db: Session = Depends(get_db)):
    return db.query(Cases).all()


@router.get("/cases/{case_id}" , response_model=CaseOut)
def get_case(case_id: int , db: Session = Depends(get_db)):
    case = db.query(Cases).filter(Cases.id == case_id).first()
    if case is None:
        raise HTTPException(status_code=404 , detail="case not found")
    return case