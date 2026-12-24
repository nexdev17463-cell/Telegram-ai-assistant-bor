from telegram.ext import Application, CallbackQueryHandler, CommandHandler

from app.bot.handlers import (
    admin_only_placeholder,
    dashboard_callback,
    feature_placeholder,
    help_command,
    id_command,
    settings_command,
    start,
    status_command,
)


def build_application(bot_token: str, settings) -> Application:
    application = Application.builder().token(bot_token).build()
    application.bot_data["settings"] = settings

    for name, callback in (
        ("start", start),
        ("help", help_command),
        ("id", id_command),
        ("status", status_command),
        ("settings", settings_command),
    ):
        application.add_handler(CommandHandler(name, callback))

    for name in ("join", "leave", "play", "pause", "resume", "stop", "skip",
                 "queue", "clearqueue", "speed", "voice"):
        application.add_handler(CommandHandler(name, feature_placeholder))

    for name in ("clonevoice", "changevoice", "deletevoice"):
        application.add_handler(CommandHandler(name, admin_only_placeholder))

    application.add_handler(CallbackQueryHandler(dashboard_callback, pattern=r"^panel:"))
    return application
