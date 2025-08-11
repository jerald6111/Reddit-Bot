import time
from collections import deque


class SimpleRateLimiter:
    def __init__(self, max_per_minute: int):
        self.max = max_per_minute
        self.timestamps = deque()

    def wait(self):
        now = time.time()
        window_start = now - 60
        while self.timestamps and self.timestamps[0] < window_start:
            self.timestamps.popleft()
        if len(self.timestamps) >= self.max:
            sleep_time = 60 - (now - self.timestamps[0])
            if sleep_time > 0:
                time.sleep(sleep_time)
        self.timestamps.append(time.time())
