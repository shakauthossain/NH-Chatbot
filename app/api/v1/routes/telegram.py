"""
Telegram bot API routes.
"""
import requests
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse
from app.services.telegram_service import TelegramService
from app.core.config import settings


router = APIRouter()

TELEGRAM_API_BASE = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}"


@router.post("/telegram/webhook")
async def telegram_webhook(request: Request):
    """Handle incoming Telegram webhooks."""
    try:
        data = await request.json()
        return TelegramService.process_webhook(data)
    except Exception as e:
        print("Webhook error:", repr(e))
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/telegram/reply/{user_id}")
def get_agent_reply(user_id: str):
    """Get agent reply for a user (FIFO)."""
    return TelegramService.get_agent_reply(user_id)


@router.get("/telegram/test")
def test_send():
    """Test Telegram message sending."""
    payload = {
        "chat_id": settings.AGENT_CHAT_ID,
        "text": "This is a test message from your FastAPI bot"
    }
    
    url = f"{TELEGRAM_API_BASE}/sendMessage"
    response = requests.post(url, json=payload)
    
    print("Payload:", payload)
    print("Status:", response.status_code)
    print("Telegram response:", response.text)
    
    return JSONResponse(content={
        "status": response.status_code,
        "response": response.json()
    })


@router.get("/telegram/health")
def telegram_health():
    """Check Telegram bot health."""
    return {
        "getMe": requests.get(f"{TELEGRAM_API_BASE}/getMe", timeout=10).json(),
        "webhook": requests.get(f"{TELEGRAM_API_BASE}/getWebhookInfo", timeout=10).json()
    }


@router.get("/telegram/debug/state")
def tg_state():
    """Get Telegram service state."""
    from app.services.telegram_service import message_map, user_replies
    return {
        "message_map_size": len(message_map),
        "user_replies_size": len(user_replies)
    }


@router.get("/telegram/debug/user/{user_id}")
def tg_user(user_id: str):
    """Get user's reply queue."""
    from app.services.telegram_service import user_replies
    return {"stored": user_replies.get(user_id)}
