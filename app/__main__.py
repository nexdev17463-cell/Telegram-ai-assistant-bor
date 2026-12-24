import logging

from app.bot.application import build_application
from app.config import ConfigurationError, load_settings


def main() -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    try:
        settings = load_settings()
    except ConfigurationError as exc:
        logging.error("Configuration error: %s", exc)
        return 2

    application = build_application(settings.bot_token, settings)
    logging.info("Story Voice Assistant starting. Admin ID: %s", settings.admin_id)
    application.run_polling(allowed_updates=["message", "callback_query"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
