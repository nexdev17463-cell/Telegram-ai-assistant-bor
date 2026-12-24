from app.config import load_settings, ConfigurationError


def main() -> int:
    try:
        settings = load_settings()
    except ConfigurationError as exc:
        print(f"Configuration error: {exc}")
        return 2

    print("Story Voice Assistant configuration loaded.")
    print(f"Admin ID configured: {settings.admin_id}")
    print("Telegram runtime integration is the next implementation milestone.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
