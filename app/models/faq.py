"""
FAQ-related Pydantic models.
"""
from pydantic import BaseModel


class FAQItem(BaseModel):
    """FAQ item model."""
    question: str
    answer: str


class FAQResponse(BaseModel):
    """FAQ response model."""
    id: str
    question: str
    answer: str
