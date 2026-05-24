#!/usr/bin/env python3
"""
Entry point for Tvesa Dashboard Application.

Run with: python main.py
"""
import sys
from pathlib import Path

# Add parent directory to path to import tvesa directly
sys.path.insert(0, str(Path(__file__).parent.parent))

import uvicorn
from app.main import app
from app.config.settings import settings


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level="info" if not settings.debug else "debug",
        env_file=".env"
    )
