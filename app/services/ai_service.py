"""
AI Service for Gemini model integration.
"""
import google.generativeai as genai
from app.core.config import settings

# Configure Gemini AI
genai.configure(api_key=settings.GOOGLE_API_KEY)

# Create Gemini model instance
gemini_model = genai.GenerativeModel(
    model_name=settings.GEMINI_MODEL,
    generation_config={"temperature": settings.GEMINI_TEMPERATURE}
)


def generate_response(prompt: str) -> str:
    """
    Generate response from Gemini AI.
    
    Args:
        prompt: Complete prompt for AI model
        
    Returns:
        AI-generated response text
    """
    response = gemini_model.generate_content(prompt)
    return response.text.strip()
