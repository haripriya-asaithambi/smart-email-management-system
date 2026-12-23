"""Central application settings, read from environment variables."""

import os
from dataclasses import dataclass
from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    gemini_api_key: str
    gemini_model: str
    database_url: str
    demo_mode: bool


def get_settings() -> Settings:
    """Load and return application settings."""

    # Load environment variables from the project root.
    load_dotenv(
        os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            ".env"
        )
    )

    key = os.getenv("GEMINI_API_KEY", "").strip()

    forced_demo = (
        os.getenv("DEMO_MODE", "false").strip().lower() == "true"
    )

    return Settings(
        gemini_api_key=key,
        gemini_model=os.getenv(
            "GEMINI_MODEL",
            "gemini-3.8-flash"
        ).strip(),
        database_url=os.getenv(
            "DATABASE_URL",
            "sqlite:///emails.db"
        ).strip(),
        demo_mode=forced_demo or not key,
    )