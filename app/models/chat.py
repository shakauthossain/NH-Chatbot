"""
Chat-related Pydantic models.
"""
from typing import Optional
from pydantic import BaseModel, EmailStr


class QuestionRequest(BaseModel):
    """Request model for chat questions."""
    query: str
    user_id: Optional[str] = None


class CallbackRequest(BaseModel):
    """Request model for callback requests."""
    name: str
    phone: str
    preferred_time: Optional[str] = None
    email: Optional[EmailStr] = None
    message: Optional[str] = None


class ChatResponse(BaseModel):
    """Standard chat response."""
    answer: str
    action: Optional[str] = None


class ContactResponse(BaseModel):
    """Contact information response."""
    action: str = "contact_request"
    contact_info: dict
    answer: str
    callback_offer: bool = True


class ServiceResponse(BaseModel):
    """Service inquiry response."""
    action: str
    services: Optional[list] = None
    service: Optional[str] = None
    answer: str
