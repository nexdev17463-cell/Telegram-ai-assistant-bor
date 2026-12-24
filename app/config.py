from dataclasses import dataclass
import os

from dotenv import load_dotenv


class ConfigurationError(ValueError):
    """Raised when required runtime configuration is missing or invalid."""


@dataclass(frozen=True, slots=True)
class Settings:
    bot_token: str
    api_id: int
    api_hash: str
    session_string: str
    admin_id: int


def load_settings() -> Settings:
    # Explicit path avoids dotenv frame-stack discovery in test/runner contexts.
    load_dotenv(dotenv_path=".env", override=False)
    required = ("BOT_TOKEN", "API_ID", "API_HASH", "SESSION_STRING", "ADMIN_ID")
    missing = [key for key in required if not os.getenv(key, "").strip()]
    if missing:
        raise ConfigurationError("Missing environment variables: " + ", ".join(missing))

    try:
        api_id = int(os.environ["API_ID"])
        admin_id = int(os.environ["ADMIN_ID"])
    except ValueError as exc:
        raise ConfigurationError("API_ID and ADMIN_ID must be integers.") from exc

    if api_id <= 0 or admin_id <= 0:
        raise ConfigurationError("API_ID and ADMIN_ID must be positive integers.")

    return Settings(
        bot_token=os.environ["BOT_TOKEN"].strip(),
        api_id=api_id,
        api_hash=os.environ["API_HASH"].strip(),
        session_string=os.environ["SESSION_STRING"].strip(),
        admin_id=admin_id,
    )
