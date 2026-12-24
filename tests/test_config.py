import pytest

from app.config import ConfigurationError, load_settings


def test_missing_configuration(monkeypatch):
    for key in ("BOT_TOKEN", "API_ID", "API_HASH", "SESSION_STRING", "ADMIN_ID"):
        monkeypatch.delenv(key, raising=False)
    with pytest.raises(ConfigurationError, match="Missing environment variables"):
        load_settings()


def test_valid_configuration(monkeypatch):
    values = {
        "BOT_TOKEN": "123:example-token",
        "API_ID": "12345",
        "API_HASH": "example-hash",
        "SESSION_STRING": "example-session",
        "ADMIN_ID": "67890",
    }
    for key, value in values.items():
        monkeypatch.setenv(key, value)
    settings = load_settings()
    assert settings.api_id == 12345
    assert settings.admin_id == 67890
    assert settings.bot_token == "123:example-token"


def test_invalid_numeric_configuration(monkeypatch):
    values = {
        "BOT_TOKEN": "token",
        "API_ID": "not-a-number",
        "API_HASH": "hash",
        "SESSION_STRING": "session",
        "ADMIN_ID": "123",
    }
    for key, value in values.items():
        monkeypatch.setenv(key, value)
    with pytest.raises(ConfigurationError, match="must be integers"):
        load_settings()
