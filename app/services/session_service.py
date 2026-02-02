"""
Session management service for chat history.
"""
import json
import time
from collections import defaultdict, deque
from typing import List, Dict
from app.db.redis_client import redis_client
from app.core.config import settings
from app.core.constants import REDIS_KEY_PREFIX


# In-memory fallback storage
_fallback_histories = defaultdict(lambda: deque(maxlen=settings.MAX_HISTORY))
_last_seen = {}


class SessionService:
    """Service for managing user chat sessions."""
    
    @staticmethod
    def get_history(user_id: str) -> List[Dict]:
        """
        Get chat history for a user.
        
        Args:
            user_id: Unique user identifier
            
        Returns:
            List of chat messages
        """
        key = f"{REDIS_KEY_PREFIX}{user_id}"
        r = redis_client.get_client()
        
        if r:
            try:
                items = r.lrange(key, -settings.MAX_HISTORY, -1)
                return [json.loads(x) for x in items]
            except Exception as e:
                print(f"Redis read failed: {e}; using fallback")
        
        return SessionService._fallback_get(user_id)
    
    @staticmethod
    def update_history(user_id: str, role: str, content: str):
        """
        Update chat history for a user.
        
        Args:
            user_id: Unique user identifier
            role: Message role (user/bot)
            content: Message content
        """
        item = {"role": role, "content": content}
        key = f"{REDIS_KEY_PREFIX}{user_id}"
        r = redis_client.get_client()
        
        if r:
            try:
                pipe = r.pipeline()
                pipe.rpush(key, json.dumps(item))
                pipe.ltrim(key, -settings.MAX_HISTORY, -1)
                pipe.expire(key, settings.HISTORY_TTL_SECONDS)
                pipe.execute()
                return
            except Exception as e:
                print(f"Redis write failed: {e}; using fallback")
        
        SessionService._fallback_update(user_id, item)
    
    @staticmethod
    def clear_history(user_id: str):
        """
        Clear chat history for a user.
        
        Args:
            user_id: Unique user identifier
        """
        key = f"{REDIS_KEY_PREFIX}{user_id}"
        r = redis_client.get_client()
        
        if r:
            try:
                r.delete(key)
            except Exception as e:
                print(f"Redis delete failed: {e}")
        
        _fallback_histories.pop(user_id, None)
        _last_seen.pop(user_id, None)
    
    @staticmethod
    def _fallback_update(user_id: str, item: Dict):
        """Update in-memory fallback storage."""
        dq = _fallback_histories[user_id]
        dq.append(item)
        _last_seen[user_id] = time.time()
    
    @staticmethod
    def _fallback_get(user_id: str) -> List[Dict]:
        """Get from in-memory fallback storage with TTL pruning."""
        ts = _last_seen.get(user_id)
        if ts and (time.time() - ts) > settings.HISTORY_TTL_SECONDS:
            _fallback_histories.pop(user_id, None)
            _last_seen.pop(user_id, None)
            return []
        return list(_fallback_histories.get(user_id, []))
