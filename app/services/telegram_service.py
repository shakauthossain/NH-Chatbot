"""
Telegram bot service for agent communication.
"""
import re
import time
import requests
from collections import defaultdict, deque
from typing import Optional, Dict
from app.core.config import settings


# Telegram API configuration
TELEGRAM_API_BASE = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}"

# In-memory storage for user replies
user_replies = defaultdict(lambda: deque(maxlen=50))
pending_requests = {}
message_map = {}


class TelegramService:
    """Service for Telegram bot operations."""
    
    @staticmethod
    def send_message(message: str, user_id: str = "anonymous") -> bool:
        """
        Send message to Telegram agent group.
        
        Args:
            message: Message to send
            user_id: User identifier
            
        Returns:
            True if sent successfully
        """
        try:
            tag = f"[USER:{user_id}]"
            full_message = (
                "👤 New user message\n"
                f"{tag}\n\n"
                f"{message}\n\n"
                f"↩️ Agents: Please REPLY to this message (or include {tag} in your reply)."
            )
            
            payload = {
                "chat_id": int(settings.AGENT_CHAT_ID),
                "text": full_message,
                "disable_web_page_preview": True,
            }
            
            url = f"{TELEGRAM_API_BASE}/sendMessage"
            resp = requests.post(url, json=payload, timeout=10)
            
            print("Sending to Telegram group...")
            print("Payload:", payload)
            print("Telegram response:", resp.status_code, resp.text)
            
            if not resp.ok:
                return False
            
            # Store message_id -> user_id for correlation
            data = resp.json()
            msg_id = (data.get("result") or {}).get("message_id")
            if msg_id is not None:
                message_map[msg_id] = user_id
            
            return True
        
        except Exception as e:
            print("Error in send_message:", str(e))
            return False
    
    @staticmethod
    def send_callback_notification(callback_data: dict) -> bool:
        """
        Send callback request notification to Telegram.
        
        Args:
            callback_data: Callback request details
            
        Returns:
            True if sent successfully
        """
        try:
            phone = callback_data.get('phone', 'N/A')
            phone_display = f"[{phone}](tel:{phone.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')})" if phone != 'N/A' else 'N/A'
            
            message = (
                "📞 *NEW CALLBACK REQUEST*\n"
                "═══════════════════════\n\n"
                f"👤 *Name:* {callback_data.get('name', 'N/A')}\n"
                f"📱 *Phone:* {phone_display}\n"
                f"⏰ *Preferred Time:* {callback_data.get('preferred_time', 'Any time')}\n"
                f"💬 *Message:* {callback_data.get('message', 'No message provided')}\n"
                f"🆔 *Reference ID:* {callback_data.get('reference_id', 'N/A')}\n"
                f"📅 *Timestamp:* {callback_data.get('timestamp', 'N/A')}\n\n"
                "🔔 *Please call this customer back as soon as possible!*"
            )
            
            payload = {
                "chat_id": int(settings.AGENT_CHAT_ID),
                "text": message,
                "disable_web_page_preview": True,
                "parse_mode": "Markdown"
            }
            
            url = f"{TELEGRAM_API_BASE}/sendMessage"
            resp = requests.post(url, json=payload, timeout=10)
            
            print("Sending callback request to Telegram...")
            print("Payload:", payload)
            print("Telegram response:", resp.status_code, resp.text)
            
            return resp.ok
        
        except Exception as e:
            print("Error in send_callback_notification:", str(e))
            return False
    
    @staticmethod
    def extract_user_tag(text: str) -> Optional[str]:
        """Extract user tag from message text."""
        if not text:
            return None
        m = re.search(r"\[USER:(.+?)\]", text)
        return m.group(1).strip() if m else None
    
    @staticmethod
    def process_webhook(data: dict) -> dict:
        """
        Process incoming Telegram webhook.
        
        Args:
            data: Webhook data
            
        Returns:
            Processing result
        """
        msg = (
            data.get("message")
            or data.get("edited_message")
            or data.get("channel_post")
            or data.get("edited_channel_post")
        )
        
        if not msg:
            return {"status": "ignored", "reason": "no usable message"}
        
        text = msg.get("text") or msg.get("caption") or ""
        
        print("[webhook] Incoming Telegram update:", msg)
        print("[webhook] Current message_map:", message_map)
        print("[webhook] Current user_replies:", {k: list(v) for k, v in user_replies.items()})
        
        from_user = (msg.get("from") or {}).get("username") \
                    or (msg.get("from") or {}).get("first_name") \
                    or "agent"
        
        # Check for reply_to_message
        rt = msg.get("reply_to_message")
        if rt:
            print("[webhook] Found reply_to_message:", rt)
            reply_to_id = rt.get("message_id")
            print("[webhook] reply_to_id:", reply_to_id)
            
            if reply_to_id in message_map:
                user_id = message_map.pop(reply_to_id)
                print(f"[webhook] Matched reply_to_id in message_map: {reply_to_id} -> {user_id}")
                user_replies[user_id].append({
                    "reply": text.strip(),
                    "from": from_user,
                    "ts": time.time(),
                })
                print(f"[webhook] matched via reply_to_id -> {user_id}")
                return {"status": "ok", "via": "reply_to_id", "user_id": user_id}
            
            # Fallback: try user tag in original text
            orig = rt.get("text") or rt.get("caption") or ""
            print("[webhook] fallback: original text for user tag:", orig)
            user_id = TelegramService.extract_user_tag(orig)
            if user_id:
                print(f"[webhook] Matched user tag in reply_to_message text: {user_id}")
                user_replies[user_id].append({
                    "reply": text.strip(),
                    "from": from_user,
                    "ts": time.time(),
                })
                print(f"[webhook] matched via reply_to_text -> {user_id}")
                return {"status": "ok", "via": "reply_to_text", "user_id": user_id}
        
        # Last resort: inline [USER:...] tag
        user_id = TelegramService.extract_user_tag(text)
        if user_id:
            print(f"[webhook] Matched inline user tag in agent message: {user_id}")
            clean = re.sub(r"\[USER:.+?\]\s*", "", text).strip()
            user_replies[user_id].append({
                "reply": clean,
                "from": from_user,
                "ts": time.time(),
            })
            print(f"[webhook] matched via inline_tag -> {user_id}")
            return {"status": "ok", "via": "inline_tag", "user_id": user_id}
        
        print("[webhook] ignored: no correlation")
        return {"status": "ignored", "reason": "no correlation"}
    
    @staticmethod
    def get_agent_reply(user_id: str) -> dict:
        """
        Get agent reply for a user (FIFO).
        
        Args:
            user_id: User identifier
            
        Returns:
            Agent reply or empty response
        """
        q = user_replies.get(user_id)
        if q and len(q):
            item = q.popleft()
            return {
                "from_agent": True,
                "message": item["reply"],
                "agent": item["from"]
            }
        return {"from_agent": False, "message": None}
