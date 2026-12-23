"""FastAPI backend entry point."""

from app import api
from backend.config import get_settings

app = api


@app.get("/health", tags=["system"])
def health():
    settings = get_settings()

    return {
        "status": "ok",
        "demo_mode": settings.demo_mode
    }