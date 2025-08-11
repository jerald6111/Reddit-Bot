import threading
from typing import Optional
from sqlalchemy.orm import Session
from ..db import SessionLocal
from ..models import BotState
from .worker import BotWorker


class BotManager:
    _instance_lock = threading.Lock()
    _instance: Optional["BotManager"] = None

    def __init__(self):
        self.thread: Optional[threading.Thread] = None
        self.worker: Optional[BotWorker] = None
        self._lock = threading.Lock()

    @classmethod
    def instance(cls) -> "BotManager":
        with cls._instance_lock:
            if cls._instance is None:
                cls._instance = BotManager()
            return cls._instance

    def start(self) -> bool:
        with self._lock:
            if self.thread and self.thread.is_alive():
                return False
            self.worker = BotWorker()
            self.thread = threading.Thread(target=self.worker.run, daemon=True)
            self.thread.start()
            # Update DB state
            db: Session = SessionLocal()
            try:
                st = db.query(BotState).first()
                if st:
                    st.is_running = True
                    db.commit()
            finally:
                db.close()
            return True

    def stop(self) -> bool:
        with self._lock:
            if self.worker:
                self.worker.stop()
            if self.thread and self.thread.is_alive():
                self.thread.join(timeout=10)
            # Update DB state
            db: Session = SessionLocal()
            try:
                st = db.query(BotState).first()
                if st:
                    st.is_running = False
                    db.commit()
            finally:
                db.close()
            self.thread = None
            self.worker = None
            return True

    def status(self) -> bool:
        if self.thread and self.thread.is_alive():
            return True
        return False
