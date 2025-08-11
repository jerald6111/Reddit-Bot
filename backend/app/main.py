from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .db import Base, engine, SessionLocal
from .config import get_settings
from .auth import router as auth_router
from .routers.keywords import router as keywords_router
from .routers.responses import router as responses_router
from .routers.settings import router as settings_router
from .routers.bot import router as bot_router
from .routers.logs import router as logs_router
from .models import BotState, Setting

settings = get_settings()

app = FastAPI(title="Reddit Bot Dashboard API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production, set to your Vercel domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth_router)
app.include_router(keywords_router)
app.include_router(responses_router)
app.include_router(settings_router)
app.include_router(bot_router)
app.include_router(logs_router)


@app.on_event("startup")
def on_startup():
    # Create tables
    Base.metadata.create_all(bind=engine)
    # Ensure single rows for bot state and settings
    db: Session = SessionLocal()
    try:
        if db.query(BotState).count() == 0:
            db.add(BotState(is_running=False))
        if db.query(Setting).count() == 0:
            db.add(Setting(
                subreddits=settings.SUBREDDITS,
                min_delay_seconds=settings.MIN_DELAY_SECONDS,
                max_delay_seconds=settings.MAX_DELAY_SECONDS,
                skip_probability=settings.SKIP_PROBABILITY,
                post_probability=settings.POST_PROBABILITY,
                rate_limit_per_minute=settings.RATE_LIMIT_PER_MINUTE,
            ))
        db.commit()
    finally:
        db.close()


@app.get("/healthz")
def healthz():
    return {"status": "ok"}
