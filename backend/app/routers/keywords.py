from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Keyword
from ..schemas import KeywordCreate, KeywordOut, KeywordUpdate
from ..auth import get_current_user

router = APIRouter(prefix="/keywords", tags=["keywords"])


@router.get("/", response_model=list[KeywordOut])
def list_keywords(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Keyword).order_by(Keyword.created_at.desc()).all()


@router.post("/", response_model=KeywordOut)
def create_keyword(data: KeywordCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    exists = db.query(Keyword).filter(Keyword.text == data.text).first()
    if exists:
        raise HTTPException(status_code=400, detail="Keyword already exists")
    kw = Keyword(text=data.text, active=data.active)
    db.add(kw)
    db.commit()
    db.refresh(kw)
    return kw


@router.put("/{keyword_id}", response_model=KeywordOut)
def update_keyword(keyword_id: int, data: KeywordUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    kw = db.get(Keyword, keyword_id)
    if not kw:
        raise HTTPException(status_code=404, detail="Not found")
    if data.text is not None:
        kw.text = data.text
    if data.active is not None:
        kw.active = data.active
    db.commit()
    db.refresh(kw)
    return kw


@router.delete("/{keyword_id}")
def delete_keyword(keyword_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    kw = db.get(Keyword, keyword_id)
    if not kw:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(kw)
    db.commit()
    return {"message": "deleted"}
