import time

class TokenBucket:
    """
    Thread-safe implementation of the Token Bucket Algorithm 
    for rate limiting.
    """
    def __init__(self, capacity: float, refill_rate: float):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity
        self.last_refill_timestamp = time.time()

    def allow_request(self, tokens_requested: int = 1) -> bool:
        now = time.time()
        
        elapsed = now - self.last_refill_timestamp
        added_tokens = elapsed * self.refill_rate
        
        self.tokens = min(self.capacity, self.tokens + added_tokens)
        self.last_refill_timestamp = now
        
        if self.tokens >= tokens_requested:
            self.tokens -= tokens_requested
            return True
            
        return False
