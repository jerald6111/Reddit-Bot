import random
import re
import time
from datetime import datetime, timedelta
from typing import Iterable, List

import praw
from sqlalchemy.orm import Session

from ..config import get_settings
from ..db import SessionLocal
from ..models import Keyword, Response, ReplyLog, Setting, NewThread
from ..utils.rate_limiter import SimpleRateLimiter


def compile_keyword_patterns(keywords: List[str]) -> List[re.Pattern]:
    patterns: List[re.Pattern] = []
    for k in keywords:
        k = k.strip()
        if not k:
            continue
        patterns.append(re.compile(r"\\b" + re.escape(k) + r"\\b", re.IGNORECASE))
    return patterns


class BotWorker:
    def __init__(self):
        self._stop = False
        self.settings = get_settings()

    def stop(self):
        self._stop = True

    def _get_reddit(self) -> praw.Reddit:
        return praw.Reddit(
            client_id=self.settings.REDDIT_CLIENT_ID,
            client_secret=self.settings.REDDIT_CLIENT_SECRET,
            username=self.settings.REDDIT_USERNAME,
            password=self.settings.REDDIT_PASSWORD,
            user_agent=self.settings.REDDIT_USER_AGENT,
        )

    def _load_runtime_settings(self, db: Session) -> Setting:
        s = db.query(Setting).first()
        assert s is not None
        return s

    def _log(self, db: Session, action: str, message: str, **kwargs):
        log = ReplyLog(action=action, message=message, **kwargs)
        db.add(log)
        db.commit()

    def _already_replied_recently(self, db: Session, post_id: str | None, comment_id: str | None, within_minutes: int = 120) -> bool:
        cutoff = datetime.utcnow() - timedelta(minutes=within_minutes)
        q = db.query(ReplyLog).filter(ReplyLog.created_at >= cutoff)
        if comment_id:
            q = q.filter(ReplyLog.comment_id == comment_id)
        if post_id:
            q = q.filter(ReplyLog.post_id == post_id)
        return db.query(q.exists()).scalar() or False

    def run(self):
        db: Session = SessionLocal()
        reddit = self._get_reddit()
        limiter = SimpleRateLimiter(self.settings.RATE_LIMIT_PER_MINUTE)
        try:
            while not self._stop:
                # Reload settings and keywords/responses periodically
                s = self._load_runtime_settings(db)
                subreddits = [x.strip() for x in (s.subreddits or self.settings.SUBREDDITS).split(",") if x.strip()]
                keywords = db.query(Keyword).filter(Keyword.active == True).all()
                kw_texts = [k.text for k in keywords]
                patterns = compile_keyword_patterns(kw_texts)

                subreddit = reddit.subreddit("+".join(subreddits)) if subreddits else None
                if not subreddit:
                    time.sleep(10)
                    continue

                # Check new submissions and comments in a small window
                # To keep complexity low and avoid streaming issues on Render free tier, we poll new items
                try:
                    for submission in subreddit.new(limit=10):
                        if self._stop:
                            break
                        text = f"{submission.title}\n{submission.selftext or ''}"
                        matched_kw = next((k for p, k in zip(patterns, kw_texts) if p.search(text)), None)
                        if matched_kw:
                            if random.random() < s.skip_probability:
                                continue
                            if self._already_replied_recently(db, post_id=submission.id, comment_id=None):
                                continue
                            # pick random response for this keyword
                            kw = next((k for k in keywords if k.text == matched_kw), None)
                            if not kw:
                                continue
                            responses = [r.content for r in kw.responses if r.active]
                            if not responses:
                                continue
                            content = random.choice(responses)
                            delay = random.randint(s.min_delay_seconds, s.max_delay_seconds)
                            time.sleep(delay)
                            limiter.wait()
                            try:
                                submission.reply(content)
                                self._log(db, action="reply", message=f"Replied to post {submission.id}", subreddit=str(submission.subreddit), post_id=submission.id, keyword_id=kw.id)
                            except Exception as e:
                                self._log(db, action="error", message=f"Error replying to post {submission.id}: {e}", subreddit=str(submission.subreddit), post_id=submission.id)

                    for comment in subreddit.comments(limit=25):
                        if self._stop:
                            break
                        text = comment.body or ""
                        matched_kw = next((k for p, k in zip(patterns, kw_texts) if p.search(text)), None)
                        if matched_kw:
                            if random.random() < s.skip_probability:
                                continue
                            if self._already_replied_recently(db, post_id=comment.link_id.split("_")[-1] if comment.link_id else None, comment_id=comment.id):
                                continue
                            kw = next((k for k in keywords if k.text == matched_kw), None)
                            if not kw:
                                continue
                            responses = [r.content for r in kw.responses if r.active]
                            if not responses:
                                continue
                            content = random.choice(responses)
                            delay = random.randint(s.min_delay_seconds, s.max_delay_seconds)
                            time.sleep(delay)
                            limiter.wait()
                            try:
                                comment.reply(content)
                                self._log(db, action="reply", message=f"Replied to comment {comment.id}", subreddit=str(comment.subreddit), post_id=comment.link_id.split("_")[-1] if comment.link_id else None, comment_id=comment.id, keyword_id=kw.id)
                            except Exception as e:
                                self._log(db, action="error", message=f"Error replying to comment {comment.id}: {e}", subreddit=str(comment.subreddit), comment_id=comment.id)

                    # Occasionally post new thread from DB list
                    if random.random() < s.post_probability and subreddits:
                        try:
                            nt = db.query(NewThread).filter(NewThread.used == False).order_by(NewThread.id.asc()).first()
                            if nt:
                                sub = nt.subreddit
                                title = nt.title
                                body = nt.body
                                delay = random.randint(s.min_delay_seconds, s.max_delay_seconds)
                                time.sleep(delay)
                                limiter.wait()
                                reddit.subreddit(sub).submit(title=title, selftext=body)
                                nt.used = True
                                nt.last_used_at = datetime.utcnow()
                                db.commit()
                                self._log(db, action="post", message=f"Posted new thread in r/{sub}: {title}", subreddit=sub)
                        except Exception as e:
                            self._log(db, action="error", message=f"Error posting new thread: {e}")

                except Exception as e:
                    self._log(db, action="error", message=f"Loop error: {e}")
                    time.sleep(10)

                # Small idle sleep to avoid tight loops
                time.sleep(5)
        finally:
            db.close()
