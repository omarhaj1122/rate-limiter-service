from typing import Dict
from app.core.algorithms import TokenBucket

class MemoryStore:
    """
    In-memory storage for managing rate-limiting buckets per user/IP.
    """
    def __init__(self, default_capacity: float = 10.0, default_refill_rate: float = 1.0):
        self._buckets: Dict[str, TokenBucket] = {}
        self.default_capacity = default_capacity
        self.default_refill_rate = default_refill_rate

    def get_bucket(self, key: str) -> TokenBucket:
        """
        Retrieves an existing TokenBucket for a key, or creates a new one if it doesn't exist.
        """
        if key not in self._buckets:
            self._buckets[key] = TokenBucket(
                capacity=self.default_capacity,
                refill_rate=self.default_refill_rate
            )
        return self._buckets[key]
