import os
from telegram import InputMediaPhoto
from bot.keyboards.keyboards import main_menu

async def start(update, context):
    # Путь к sunny.jpg
    sunny_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../photos/sunny.jpg"))

    # Если уже есть сообщение, его можно не трогать — иначе создаём новое
    await update.message.reply_photo(
        photo=open(sunny_path, "rb"),
        caption="Выберите раздел:",
        reply_markup=main_menu()
    )
