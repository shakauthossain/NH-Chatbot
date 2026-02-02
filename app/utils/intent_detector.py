"""
Intent detection utilities.
Detects user intent from natural language queries.
"""
from app.core.constants import (
    SCHEDULE_KEYWORDS, AGENT_KEYWORDS, CONTACT_KEYWORDS,
    GENERAL_SERVICE_KEYWORDS, SERVICE_CATEGORIES
)


def detect_schedule_intent(user_input: str) -> bool:
    """
    Detect if user wants to schedule a meeting.
    Uses keyword-based detection for efficiency.
    """
    input_lower = user_input.lower().strip()
    return any(keyword in input_lower for keyword in SCHEDULE_KEYWORDS)


def detect_agent_intent(user_input: str) -> bool:
    """
    Detect if user wants to talk to a human agent.
    Uses keyword-based detection.
    """
    input_lower = user_input.lower().strip()
    return any(keyword in input_lower for keyword in AGENT_KEYWORDS)


def detect_contact_intent(user_input: str) -> bool:
    """
    Detect if user is asking for contact information.
    Uses keyword-based detection.
    """
    input_lower = user_input.lower().strip()
    return any(keyword in input_lower for keyword in CONTACT_KEYWORDS)


def detect_services_intent(user_input: str) -> bool:
    """
    Detect if user is asking about general services list.
    Returns False if it's a specific service inquiry.
    """
    input_lower = user_input.lower().strip()
    
    # Check if it's a specific service inquiry first
    is_specific, _, _ = detect_specific_service_inquiry(user_input)
    if is_specific:
        return False
    
    # Check for general service list requests
    return any(keyword in input_lower for keyword in GENERAL_SERVICE_KEYWORDS)


def detect_specific_service_inquiry(user_input: str) -> tuple:
    """
    Detect if user is asking about a specific service.
    
    Returns:
        tuple: (is_specific, enhanced_query, service_name)
    """
    input_lower = user_input.lower().strip()
    
    for keyword, service_name in SERVICE_CATEGORIES.items():
        if keyword in input_lower:
            # Create an enhanced query for better FAQ searching
            enhanced_query = f"Tell me about {service_name} services of yours. What does Notionhive offer for {service_name}?"
            return True, enhanced_query, service_name
    
    return False, None, None
