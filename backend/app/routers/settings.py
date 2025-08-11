from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Setting
from ..schemas import SettingsIn, SettingsOut
from ..auth import get_current_user

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("/", response_model=SettingsOut)
def get_settings_api(db: Session = Depends(get_db), user=Depends(get_current_user)):
    s = db.query(Setting).first()
    assert s is not None
    return SettingsOut(
        id=s.id,
        subreddits=s.subreddits,
        min_delay_seconds=s.min_delay_seconds,
        max_delay_seconds=s.max_delay_seconds,
        skip_probability=s.skip_probability,
        post_probability=s.post_probability,
        rate_limit_per_minute=s.rate_limit_per_minute,
    )


@router.put("/", response_model=SettingsOut)
def update_settings_api(data: SettingsIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    s = db.query(Setting).first()
    assert s is not None
    s.subreddits = data.subreddits
    s.min_delay_seconds = data.min_delay_seconds
    s.max_delay_seconds = data.max_delay_seconds
    s.skip_probability = data.skip_probability
    s.post_probability = data.post_probability
    s.rate_limit_per_minute = data.rate_limit_per_minute
    db.commit()
    db.refresh(s)
    return s
