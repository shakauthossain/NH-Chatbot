"""
General helper utilities.
"""
import time
from typing import Dict, Any


def generate_timestamp() -> str:
    """Generate current timestamp string."""
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def generate_user_id() -> str:
    """Generate a unique user ID based on timestamp."""
    return f"user_{int(time.time()*1000)}"


def format_contact_response(callback_offer: bool = True) -> Dict[str, Any]:
    """
    Format contact information response.
    
    Args:
        callback_offer: Whether to offer callback
        
    Returns:
        Formatted contact response dictionary
    """
    from app.core.constants import CONTACT_INFO
    
    answer = (
        "Here's how you can reach us:\n\n"
        f"**Phone:** [{CONTACT_INFO['phone']}]({CONTACT_INFO['phone_link']}) 📞\n\n"
        f"**Email:** [{CONTACT_INFO['email']}]({CONTACT_INFO['email_link']}) 📧\n\n"
    )
    
    if callback_offer:
        answer += "Would you like us to call you back? We'd be happy to reach out to you directly! Just say **'yes'** and I'll get your details to arrange a callback!"
    
    return {
        "action": "contact_request",
        "contact_info": CONTACT_INFO,
        "answer": answer,
        "callback_offer": callback_offer
    }
