"""
Redis client wrapper for session management.
"""
import redis
from typing import Optional
from app.core.config import settings


class RedisClient:
    """Redis client wrapper with fallback support."""
    
    def __init__(self):
        self.client: Optional[redis.Redis] = None
        self._connect()
    
    def _connect(self):
        """Attempt to connect to Redis."""
        try:
            if settings.REDIS_URL:
                self.client = redis.from_url(
                    settings.REDIS_URL,
                    decode_responses=True,
                    socket_connect_timeout=2,
                    socket_timeout=2,
                    retry_on_timeout=True,
                )
                self.client.ping()
                print("Redis connected successfully")
            else:
                print("REDIS_URL not set, using in-memory fallback")
        except Exception as e:
            print(f"Redis unavailable ({e}), using in-memory fallback")
            self.client = None
    
    def is_available(self) -> bool:
        """Check if Redis is available."""
        return self.client is not None
    
    def get_client(self) -> Optional[redis.Redis]:
        """Get Redis client instance."""
        return self.client


# Global Redis client instance
redis_client = RedisClient()
