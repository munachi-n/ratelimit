import time
from collections import defaultdict
from threading import Lock

class RateLimiter:
    def __init__(self, max_requests, window_seconds):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(list)
        self.lock = Lock()
    
    def is_allowed(self, key):
        with self.lock:
            now = time.time()
            cutoff = now - self.window_seconds
            
            self.requests[key] = [t for t in self.requests[key] if t > cutoff]
            
            if len(self.requests[key]) >= self.max_requests:
                return False
            
            self.requests[key].append(now)
            return True
    
    def reset(self, key):
        with self.lock:
            if key in self.requests:
                del self.requests[key]
    
    def get_remaining(self, key):
        with self.lock:
            now = time.time()
            cutoff = now - self.window_seconds
            self.requests[key] = [t for t in self.requests[key] if t > cutoff]
            return max(0, self.max_requests - len(self.requests[key]))
