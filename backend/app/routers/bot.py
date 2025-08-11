from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import BotState
from ..schemas import BotStatusOut
from ..auth import get_current_user
from ..bot.manager import BotManager

router = APIRouter(prefix="/bot", tags=["bot"])


@router.post("/start", response_model=BotStatusOut)
def start_bot(db: Session = Depends(get_db), user=Depends(get_current_user)):
    BotManager.instance().start()
    st = db.query(BotState).first()
    return BotStatusOut(is_running=bool(st and st.is_running))


@router.post("/stop", response_model=BotStatusOut)
def stop_bot(db: Session = Depends(get_db), user=Depends(get_current_user)):
    BotManager.instance().stop()
    st = db.query(BotState).first()
    return BotStatusOut(is_running=bool(st and st.is_running))


@router.get("/status", response_model=BotStatusOut)
def bot_status(db: Session = Depends(get_db), user=Depends(get_current_user)):
    st = db.query(BotState).first()
    return BotStatusOut(is_running=bool(st and st.is_running))
