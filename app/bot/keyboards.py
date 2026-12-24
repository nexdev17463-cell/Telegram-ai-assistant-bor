from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def dashboard_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("🎧 Player", callback_data="panel:player"),
                InlineKeyboardButton("📚 Story Help", callback_data="panel:stories"),
            ],
            [
                InlineKeyboardButton("⚙️ Settings", callback_data="panel:settings"),
                InlineKeyboardButton("📊 Status", callback_data="panel:status"),
            ],
            [InlineKeyboardButton("❔ Commands", callback_data="panel:help")],
        ]
    )
