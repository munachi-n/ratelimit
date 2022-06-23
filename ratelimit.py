from collections import defaultdict


class RateLimiter:
    def __init__(self, max_requests, time_window):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = defaultdict(list)

    def is_allowed(self, key):
        import time

        now = time.time()
        self.requests[key] = [
            t for t in self.requests[key] if now - t < self.time_window
        ]
        if len(self.requests[key]) < self.max_requests:
            self.requests[key].append(now)
            return True
        return False

    def reset(self, key):
        if key in self.requests:
            del self.requests[key]
