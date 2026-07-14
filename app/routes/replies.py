from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth.dependencies import get_current_user
from app.models.replies import Reply
from app.models.cases import Cases
from app.schemas.reply import ReplyCreate, ReplyOut
from app.models.users import User
from app.schemas.case import CaseOut

router = APIRouter()

@router.post("/cases/{case_id}/replies", response_model=ReplyOut)
def create_reply(case_id: int, reply_data: ReplyCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    case = db.query(Cases).filter(Cases.id == case_id).first()
    if case is None:
        raise HTTPException(status_code=404, detail="case not found")
    
    new_reply = Reply(
    text=reply_data.text,
    case_id=case_id,
    creator_id=current_user.id,
    parent_reply_id=reply_data.parent_reply_id
    )
    db.add(new_reply)
    db.commit()
    db.refresh(new_reply)
    return new_reply



@router.get("/cases/{case_id}/replies", response_model=list[ReplyOut])
def list_replies(case_id: int, db: Session = Depends(get_db)):
    case = db.query(Cases).filter(Cases.id == case_id).first()
    if case is None:
        raise HTTPException(status_code=404, detail="case not found")
    return db.query(Reply).filter(Reply.case_id == case_id).all()


@router.post("/cases/{case_id}/replies/{reply_id}/mark-solved", response_model=CaseOut)
def mark_solved(case_id: int, reply_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    case = db.query(Cases).filter(Cases.id == case_id).first()
    if case is None:
        raise HTTPException(status_code=404, detail="case not found")
    if current_user.id != getattr(case, "creator_id"):
        raise HTTPException(status_code=403, detail="only case creator can mark it solved")
    reply = db.query(Reply).filter(Reply.id == reply_id).first()
    if reply is None:
        raise HTTPException(status_code=404, detail="reply not found")
    if getattr(reply, "case_id") != case_id:
        raise HTTPException(status_code=400, detail="reply does not belong to this case")
    case.is_solved = True  # type: ignore[assignment]
    case.solved_reply_id = reply_id  # type: ignore[assignment]
    db.commit()
    db.refresh(case)
    return case
