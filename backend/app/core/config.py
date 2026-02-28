"""Configuration settings for the UML Diagram Generator backend."""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application configuration."""
    
    PROJECT_NAME: str = "AI-Based UML Diagram Generator"
    PROJECT_VERSION: str = "1.0.0"
    
    # API Configuration
    API_PREFIX: str = "/api/v1"
    DEBUG: bool = True
    
    # File Upload Configuration
    UPLOAD_DIR: str = "uploads"
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: list = [".pdf", ".docx", ".txt", ".doc"]
    
    # NLP Configuration
    SPACY_MODEL: str = "en_core_web_sm"
    
    # LLM Configuration
    OPENAI_API_KEY: Optional[str] = None
    LLM_MODEL: str = "gpt-3.5-turbo"
    
    # Output Configuration
    OUTPUT_DIR: str = "outputs"
    INCLUDE_CONFIDENCE_SCORES: bool = True
    MIN_CONFIDENCE_THRESHOLD: float = 0.5
    
    # CORS Configuration
    CORS_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
