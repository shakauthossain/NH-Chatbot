"""
Google Calendar-related Pydantic models.
"""
from typing import Optional, List
from pydantic import BaseModel, EmailStr


class MeetingRequest(BaseModel):
    """Request model for scheduling meetings."""
    date: str  # "YYYY-MM-DD" format
    time: str  # "HH:MM PM" format
    user_email: EmailStr
    user_name: Optional[str] = None
    user_phone: Optional[str] = None
    company_name: Optional[str] = None
    summary: Optional[str] = None
    description: Optional[str] = None
    guest_emails: Optional[List[EmailStr]] = None


class MeetingResponse(BaseModel):
    """Response model for scheduled meetings."""
    message: str
    event_link: str
    meet_link: str
