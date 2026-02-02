"""
Core configuration management for NH Chatbot.
Centralizes all environment variables and settings.
"""
import os
from functools import lru_cache
from typing import Optional
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    APP_NAME: str = "NH Chatbot"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Google Gemini AI
    GOOGLE_API_KEY: str
    GEMINI_MODEL: str = "gemini-2.5-flash-lite"
    GEMINI_TEMPERATURE: float = 0.4
    
    # Google OAuth & Calendar
    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str
    REDIRECT_URI: str
    GOOGLE_ACCESS_TOKEN: str
    GOOGLE_REFRESH_TOKEN: str
    
    # Telegram
    TELEGRAM_BOT_TOKEN: str
    AGENT_CHAT_ID: int
    
    # Redis
    REDIS_URL: Optional[str] = None
    
    # Session Management
    MAX_HISTORY: int = 7
    HISTORY_TTL_SECONDS: int = 1800  # 30 minutes
    
    # Vector Search
    SIMILARITY_THRESHOLD: float = 0.1
    TOP_K_RESULTS: int = 3
    
    # Timezone
    TIMEZONE: str = "Asia/Dhaka"
    
    # File Paths
    FAQ_CSV_PATH: str = "app/data/faqs.csv"
    SERVICES_FAQ_CSV_PATH: str = "app/data/services_faq.csv"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


# Convenience exports
settings = get_settings()
