"""Settings for the chosen environment (ENV=qa|staging). OS variables win over the file."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    env: str
    base_url: str
    timeout_s: float
    username: str
    password: str


def load_settings() -> Settings:
    env = os.getenv("ENV", "qa")
    env_file = Path(__file__).parent / f"{env}.env"
    if not env_file.exists():
        raise FileNotFoundError(f"No config for ENV={env}: {env_file}")
    load_dotenv(env_file, override=False)
    return Settings(
        env=env,
        base_url=os.environ["API_BASE_URL"].rstrip("/"),
        timeout_s=float(os.getenv("REQUEST_TIMEOUT_S", "15")),
        # Restful Booker's published demo credentials; use CI secrets for a real system
        username=os.getenv("API_USER", "admin"),
        password=os.getenv("API_PASSWORD", "password123"),
    )
