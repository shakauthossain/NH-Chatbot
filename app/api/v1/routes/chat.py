"""
Chat API routes.
"""
from fastapi import APIRouter, HTTPException
from app.models.chat import QuestionRequest, CallbackRequest
from app.services.session_service import SessionService
from app.services.faq_service import FAQService
from app.services.ai_service import generate_response
from app.services.telegram_service import TelegramService
from app.utils.intent_detector import (
    detect_schedule_intent, detect_contact_intent,
    detect_services_intent, detect_specific_service_inquiry
)
from app.utils.prompt_builder import build_chat_prompt, clear_greeting_status
from app.utils.helpers import generate_user_id, generate_timestamp, format_contact_response
from app.core.constants import SERVICES_LIST
import uuid


router = APIRouter()


@router.post("/ask")
async def ask_question(request: QuestionRequest):
    """
    Main chat endpoint with intelligent intent detection.
    """
    query = request.query.strip()
    user_id = request.user_id or generate_user_id()
    
    # Detect scheduling intent
    if detect_schedule_intent(query):
        return {
            "action": "schedule_meeting",
            "answer": "Sure! Let's schedule your meeting. Please choose a date and time."
        }
    
    # Detect contact requests
    if detect_contact_intent(query):
        return format_contact_response(callback_offer=True)
    
    # Check for specific service inquiries
    is_specific_service, enhanced_query, service_name = detect_specific_service_inquiry(query)
    if is_specific_service:
        try:
            context = FAQService.search_faqs(enhanced_query, k=3)
        except Exception as e:
            print(f"FAQ search failed for specific service: {e}")
            context = "No specific FAQ context available."
        
        # Update history and generate response
        SessionService.update_history(user_id, "user", query)
        prompt = build_chat_prompt(context, f"Tell me about {service_name} services that Notionhive offers. {query}", user_id)
        
        try:
            answer = generate_response(prompt)
            SessionService.update_history(user_id, "bot", answer)
            return {
                "action": "specific_service_inquiry",
                "service": service_name,
                "answer": answer
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    # Detect general services inquiry
    if detect_services_intent(query):
        return {
            "action": "services_inquiry",
            "services": SERVICES_LIST,
            "answer": "Here are our comprehensive services. Ready to transform your digital presence?"
        }
    
    # Default: FAQ search and AI response
    try:
        context = FAQService.search_faqs(query, k=3)
    except Exception as e:
        print(f"FAQ search failed: {e}")
        context = "No specific FAQ context available."
    
    # Update history and generate response
    SessionService.update_history(user_id, "user", query)
    prompt = build_chat_prompt(context, query, user_id)
    
    try:
        answer = generate_response(prompt)
        SessionService.update_history(user_id, "bot", answer)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/end-agent-session/{user_id}")
def end_session(user_id: str):
    """End user session and clear history."""
    SessionService.clear_history(user_id)
    clear_greeting_status(user_id)
    return {"message": f"Agent session ended and memory cleared for {user_id}"}


@router.post("/request-callback")
async def request_callback(request: CallbackRequest):
    """Handle callback request from user."""
    try:
        reference_id = str(uuid.uuid4())[:8]
        
        callback_data = {
            "name": request.name,
            "phone": request.phone,
            "preferred_time": request.preferred_time,
            "email": request.email,
            "message": request.message,
            "timestamp": generate_timestamp(),
            "status": "pending",
            "reference_id": reference_id
        }
        
        print(f"New callback request: {callback_data}")
        
        # Send to Telegram
        telegram_sent = TelegramService.send_callback_notification(callback_data)
        if telegram_sent:
            print("Callback request sent to Telegram successfully!")
        else:
            print("Failed to send callback request to Telegram")
        
        return {
            "message": "Thank you! We've received your callback request and will reach out to you soon.",
            "status": "success",
            "reference_id": reference_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
def health_check():
    """API health check."""
    return {"Hello": "It is working!"}
