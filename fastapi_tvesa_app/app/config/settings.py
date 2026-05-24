"""Settings and environment configuration."""
import os
from functools import lru_cache
from typing import Optional


class Settings:
    """Application settings loaded from environment."""

    def __init__(self) -> None:
        """Initialize settings from environment variables."""
        self.debug: bool = os.getenv("DEBUG", "false").lower() == "true"
        self.environment: str = os.getenv("ENVIRONMENT", "development")
        self.secret_key: str = os.getenv(
            "SECRET_KEY", "dev-secret-key-change-in-production"
        )
        self.api_title: str = "Tvesa SaaS Dashboard"
        self.api_version: str = "1.0.0"
        self.api_description: str = "FastAPI + Tvesa SaaS Dashboard Application"
        
        # Security
        self.jwt_expiration_hours: int = int(os.getenv("JWT_EXPIRATION_HOURS", "24"))
        self.password_min_length: int = 8
        
        # Database
        self.database_url: str = os.getenv(
            "DATABASE_URL", "sqlite:///./tvesa_dashboard.db"
        )
        
        # Streaming
        self.chunk_size: int = 4096
        self.stream_timeout: int = 30
        
        # CORS
        self.allowed_origins: list = [
            "http://localhost",
            "http://localhost:8000",
            "http://127.0.0.1:8000",
        ]
        
        # WebSocket
        self.ws_heartbeat_interval: int = 30


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


# Export settings singleton
settings = get_settings()
