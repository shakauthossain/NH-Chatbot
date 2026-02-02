"""
Telegram-related Pydantic models.
"""
from pydantic import BaseModel


class TelegramMessage(BaseModel):
    """Telegram message model."""
    message: str
    user_id: str = "anonymous"


class AgentReply(BaseModel):
    """Agent reply model."""
    from_agent: bool
    message: str = None
    agent: str = None
