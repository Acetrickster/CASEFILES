from sqlalchemy import or_
from sqlalchemy.orm import Session
from fastapi import APIRouter , Depends , HTTPException
from app.models.cases import Cases
from app.schemas.case import CaseOut
from app.database import get_db

router = APIRouter()
@router.get("/cases/search", response_model=list[CaseOut])

def search_cases(
    q: str = "",
    db: Session = Depends(get_db)
):

    if not q:
        return db.query(Cases).all()

    results = db.query(Cases).filter(
        or_(
            Cases.title.ilike("%" + q + "%"),       
            Cases.body_text.ilike("%" + q + "%")   
        )
    ).all()

    return results