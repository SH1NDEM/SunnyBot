from telegram import Update
from telegram.ext import ContextTypes

from keyboards.menus import main_menu


MAIN_TEXT = (
    "<b>Добро пожаловать 👋</b>\n\n"
    "Выберите раздел, который вам подходит:"
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        await update.message.reply_text(
            MAIN_TEXT,
            reply_markup=main_menu(),
            parse_mode="HTML"
        )
