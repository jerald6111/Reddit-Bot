from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import ReplyLog
from ..schemas import ReplyLogOut
from ..auth import get_current_user

router = APIRouter(prefix="/logs", tags=["logs"])


@router.get("/recent", response_model=list[ReplyLogOut])
def recent_logs(limit: int = Query(default=50, le=200), db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(ReplyLog).order_by(ReplyLog.created_at.desc()).limit(limit).all()
