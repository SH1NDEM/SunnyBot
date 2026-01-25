from telegram import Update
from telegram.ext import ContextTypes

from keyboards.menus import back_to_main
from texts.kids import KIDS_TEXT


async def kids_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    await query.edit_message_text(
        KIDS_TEXT,
        reply_markup=back_to_main(),
        parse_mode="HTML"
    )
