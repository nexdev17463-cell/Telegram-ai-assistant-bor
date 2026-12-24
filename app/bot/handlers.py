from telegram import Update
from telegram.ext import ContextTypes

from app.bot.keyboards import dashboard_keyboard


def is_admin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    settings = context.application.bot_data["settings"]
    user = update.effective_user
    return bool(user and user.id == settings.admin_id)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    name = user.first_name if user else "there"
    text = (
        f"🎙️ <b>STORY VOICE ASSISTANT</b>\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"Welcome, {name}.\n\n"
        f"Send a story or supported audio file here. Select a story message and use /play "
        f"after playback integration is enabled.\n\n"
        f"<i>Voice Chat engine: setup in progress</i>"
    )
    if update.message:
        await update.message.reply_text(text, parse_mode="HTML", reply_markup=dashboard_keyboard())


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "<b>📖 COMMAND CENTER</b>\n━━━━━━━━━━━━━━━━━━\n"
        "/start — Open dashboard\n/help — Show commands\n/id — Show your Telegram ID\n"
        "/status — Runtime status\n/settings — Bot settings\n"
        "/join /leave — Voice Chat controls\n/play — Play replied story\n"
        "/pause /resume /stop /skip — Playback controls\n"
        "/queue /clearqueue — Queue controls\n/speed /voice — Speech settings\n\n"
        "<b>Admin voice controls</b>\n"
        "/clonevoice /changevoice /deletevoice — Admin-only voice profile controls"
    )
    if update.message:
        await update.message.reply_text(text, parse_mode="HTML")


async def id_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    if update.message and user:
        await update.message.reply_text(f"Your Telegram ID: <code>{user.id}</code>", parse_mode="HTML")


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    admin = is_admin(update, context)
    text = (
        "📊 <b>SYSTEM STATUS</b>\n━━━━━━━━━━━━━━━━━━\n"
        "Bot API: <b>Online</b>\nVoice Chat: <b>Not connected</b>\n"
        "Story playback: <b>Not enabled</b>\n"
        f"Your role: <b>{'Admin' if admin else 'User'}</b>"
    )
    if update.message:
        await update.message.reply_text(text, parse_mode="HTML")


async def settings_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (
        "⚙️ <b>SETTINGS</b>\n━━━━━━━━━━━━━━━━━━\n"
        "Default voice: Not configured\nSpeech speed: Default\n"
        "Playback: Not enabled yet\n\nOnly the admin can manage the default cloned voice."
    )
    if update.message:
        await update.message.reply_text(text, parse_mode="HTML")


async def admin_only_placeholder(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    if not is_admin(update, context):
        await update.message.reply_text("⛔ This command is restricted to the bot admin.")
        return
    await update.message.reply_text(
        "This admin feature is not active yet. The voice engine must be integrated first."
    )


async def feature_placeholder(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        await update.message.reply_text(
            "⏳ This feature is not active yet. Telegram dashboard is online; "
            "Voice Chat and playback integration are the next development stage."
        )


async def dashboard_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not query:
        return
    await query.answer()
    section = query.data.split(":", 1)[1]
    messages = {
        "help": "Use /help to see all commands.",
        "status": "Bot API: Online\nVoice Chat: Not connected\nPlayback: Not enabled",
        "settings": "Default voice: Not configured\nOnly the admin can manage the default voice.",
        "player": "The player will activate after Voice Chat integration.",
        "stories": "Supported formats planned: Telegram text, TXT, PDF, DOCX and common audio formats.",
    }
    await query.message.reply_text(messages.get(section, "Unknown dashboard section."))
