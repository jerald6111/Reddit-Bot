from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Keyword, Response
from ..schemas import ResponseCreate, ResponseOut, ResponseUpdate
from ..auth import get_current_user

router = APIRouter(prefix="/responses", tags=["responses"])


@router.get("/", response_model=list[ResponseOut])
def list_responses(keyword_id: int | None = Query(default=None), db: Session = Depends(get_db), user=Depends(get_current_user)):
    q = db.query(Response)
    if keyword_id is not None:
        q = q.filter(Response.keyword_id == keyword_id)
    return q.order_by(Response.created_at.desc()).all()


@router.post("/", response_model=ResponseOut)
def create_response(data: ResponseCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    kw = db.get(Keyword, data.keyword_id)
    if not kw:
        raise HTTPException(status_code=404, detail="Keyword not found")
    resp = Response(keyword_id=data.keyword_id, content=data.content, active=data.active)
    db.add(resp)
    db.commit()
    db.refresh(resp)
    return resp


@router.put("/{response_id}", response_model=ResponseOut)
def update_response(response_id: int, data: ResponseUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    resp = db.get(Response, response_id)
    if not resp:
        raise HTTPException(status_code=404, detail="Not found")
    if data.content is not None:
        resp.content = data.content
    if data.active is not None:
        resp.active = data.active
    db.commit()
    db.refresh(resp)
    return resp


@router.delete("/{response_id}")
def delete_response(response_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    resp = db.get(Response, response_id)
    if not resp:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(resp)
    db.commit()
    return {"message": "deleted"}
