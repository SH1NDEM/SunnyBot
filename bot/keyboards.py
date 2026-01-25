from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👨‍👩‍👧 Родителям", callback_data="parents")],
        [InlineKeyboardButton("🧒 Детям", callback_data="kids")],
        [InlineKeyboardButton("🤝 Партнёрам", callback_data="partners")],
        [InlineKeyboardButton("📄 Документы", callback_data="docs")],
        [InlineKeyboardButton("ℹ️ О нас", callback_data="about")]
    ])

def back_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Назад", callback_data="back")]
    ])
