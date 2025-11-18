"""Configuration module for loading environment variables."""

import os
from typing import List
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""

    # AI Model Configuration
    LLM_API_TOKEN: str = os.getenv("LLM_API_TOKEN", "")
    LLM_BASE_URL: str = os.getenv("LLM_BASE_URL", "")
    LLM_MODEL_ID: str = os.getenv("LLM_MODEL_ID", "gpt-4o")
    
    # API Configuration
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    CORS_ORIGINS: List[str] = os.getenv(
        "CORS_ORIGINS", 
        "http://localhost:3000,http://localhost:5173"
    ).split(",")
    
    # Agent Configuration
    AGENT_NAME: str = os.getenv("AGENT_NAME", "TaskAgent")
    AGENT_DESCRIPTION: str = os.getenv(
        "AGENT_DESCRIPTION", 
        "AI assistant for task management"
    )
    MAX_ITERATIONS: int = int(os.getenv("MAX_ITERATIONS", "10"))
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", "1.0"))
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    def validate(self) -> None:
        """Validate required settings."""
        if not self.LLM_API_TOKEN:
            raise ValueError(
                "LLM_API_TOKEN is required. Please set it in your .env file."
            )


# Global settings instance
settings = Settings()
