# keyboards.py
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👨‍👩‍👧 Родителям", callback_data="parents")],
        [InlineKeyboardButton("👶 Детям", callback_data="kids")],
        [InlineKeyboardButton("🤝 Партнёрам", callback_data="partners")],
        [InlineKeyboardButton("🏢 Организациям", callback_data="orgs")],
        [InlineKeyboardButton("ℹ️ О нас", callback_data="about")],
    ])

def about_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Иван", callback_data="about_ivan")],
        [InlineKeyboardButton("Мария", callback_data="about_maria")],
        [InlineKeyboardButton("Алексей", callback_data="about_alexey")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="main")],
    ])

def back_to_main():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Назад", callback_data="main")]
    ])

def back_to_about():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Назад", callback_data="about")]
    ])
