from datetime import datetime
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import relationship, Mapped, mapped_column
from .db import Base


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Keyword(Base):
    __tablename__ = "keywords"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    text: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    responses: Mapped[list["Response"]] = relationship("Response", back_populates="keyword", cascade="all, delete-orphan")


class Response(Base):
    __tablename__ = "responses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    keyword_id: Mapped[int] = mapped_column(ForeignKey("keywords.id", ondelete="CASCADE"), index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    keyword: Mapped[Keyword] = relationship("Keyword", back_populates="responses")


class BotState(Base):
    __tablename__ = "bot_state"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    is_running: Mapped[bool] = mapped_column(Boolean, default=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Setting(Base):
    __tablename__ = "settings"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    subreddits: Mapped[str] = mapped_column(String(500), default="")
    min_delay_seconds: Mapped[int] = mapped_column(Integer, default=15)
    max_delay_seconds: Mapped[int] = mapped_column(Integer, default=120)
    skip_probability: Mapped[float] = mapped_column(Float, default=0.2)
    post_probability: Mapped[float] = mapped_column(Float, default=0.05)
    rate_limit_per_minute: Mapped[int] = mapped_column(Integer, default=60)


class ReplyLog(Base):
    __tablename__ = "reply_logs"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    keyword_id: Mapped[int | None] = mapped_column(ForeignKey("keywords.id"), nullable=True)
    subreddit: Mapped[str | None] = mapped_column(String(100))
    post_id: Mapped[str | None] = mapped_column(String(20))
    comment_id: Mapped[str | None] = mapped_column(String(20))
    action: Mapped[str] = mapped_column(String(30), default="reply")  # reply | post | error | info
    message: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)


class NewThread(Base):
    __tablename__ = "new_threads"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    subreddit: Mapped[str] = mapped_column(String(100), index=True)
    title: Mapped[str] = mapped_column(String(300))
    body: Mapped[str] = mapped_column(Text, default="")
    used: Mapped[bool] = mapped_column(Boolean, default=False)
    last_used_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    __table_args__ = (UniqueConstraint("subreddit", "title", name="uq_subreddit_title"),)
