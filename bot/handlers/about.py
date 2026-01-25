from telegram import Update
from telegram.ext import ContextTypes

from bot.keyboards.menus import main_menu, about_menu, back_to_about
from bot.texts.about import ABOUT_TEXT, PEOPLE


async def about_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "about":
        await query.edit_message_text(
            ABOUT_TEXT,
            reply_markup=about_menu(),
            parse_mode="HTML"
        )

    elif data == "main":
        await query.edit_message_text(
            "<b>Добро пожаловать 👋</b>\n\nВыберите раздел:",
            reply_markup=main_menu(),
            parse_mode="HTML"
        )

    elif data in PEOPLE:
        person = PEOPLE[data]

        await query.message.delete()
        await query.message.chat.send_photo(
            photo=person["photo"],
            caption=person["text"],
            reply_markup=back_to_about(),
            parse_mode="HTML"
        )
