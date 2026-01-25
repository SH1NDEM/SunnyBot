from telegram import Update
from telegram.ext import ContextTypes

from texts import MAIN_TEXT, SECTION_TEXTS
from keyboards import main_keyboard, back_keyboard


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        MAIN_TEXT,
        reply_markup=main_keyboard(),
        parse_mode="Markdown"
    )


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "back":
        await query.edit_message_text(
            MAIN_TEXT,
            reply_markup=main_keyboard(),
            parse_mode="Markdown"
        )
        return

    text = SECTION_TEXTS.get(query.data)
    if text:
        await query.edit_message_text(
            text,
            reply_markup=back_keyboard(),
            parse_mode="Markdown"
        )
