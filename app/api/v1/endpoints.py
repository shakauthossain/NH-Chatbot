"""
API v1 endpoint aggregation.
"""
from fastapi import APIRouter
from app.api.v1.routes import chat, faq, calendar, telegram, auth

# Create API v1 router
api_router = APIRouter()

# Include all route modules
api_router.include_router(chat.router, tags=["chat"])
api_router.include_router(faq.router, tags=["faq"])
api_router.include_router(calendar.router, tags=["calendar"])
api_router.include_router(telegram.router, tags=["telegram"])
api_router.include_router(auth.router, tags=["auth"])
