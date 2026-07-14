from sqlalchemy.exc import IntegrityError
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.users import User
from app.models.cases import Cases
from app.models.case_votes import CaseVotes
from app.models.reply_votes import ReplyVotes
from app.schemas.vote import VoteIn
from app.auth.dependencies import get_current_user
router = APIRouter()
from app.routes.replies import Reply

@router.post("/cases/{case_id}/vote" )
def vote_case(case_id: int , vote_data: VoteIn , db: Session = Depends(get_db), current_user: User= Depends(get_current_user)):
    case = db.query(Cases).filter(Cases.id == case_id).first()
    if case is None:
        raise HTTPException(status_code=404, detail="case not found")
    
    new_vote = CaseVotes(
        user_id= current_user.id,
        case_id = case_id,
        direction = vote_data.direction
    )

    db.add(new_vote)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400 , detail="you have already voted on this case")
    db.refresh(new_vote)
    return {"details": "vote recorded"}

@router.post("/replies/{reply_id}/vote")
def vote_reply(reply_id: int, vote_data: VoteIn, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    reply = db.query(Reply).filter(Reply.id == reply_id).first()
    if reply is None:
        raise HTTPException(status_code=404, detail="reply not found")
    new_vote = ReplyVotes(
        user_id=current_user.id,
        reply_id=reply_id,
        direction=vote_data.direction
    )
    db.add(new_vote)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="you have already voted on this reply")
    db.refresh(new_vote)
    return {"detail": "vote recorded"}