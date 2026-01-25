import os
from telegram import InputMediaPhoto
from bot.keyboards.keyboards import main_menu, about_menu, back_to_main, back_to_about
from .about import about_handler

# Тексты заглушек для каждой категории
DEVELOPMENT_TEXT = {
    "parents": (
        "🚧 Раздел Родителям — пока в разработке!\n\n"
        "Что будет:\n"
        "- Часто задаваемые вопросы\n"
        "- Документы, необходимые для заезда\n"
        "- Документы для оформления договора\n"
        "- Категории граждан, которые могут претендовать на льготную путевку"
    ),
    "kids": (
        "🚧 Раздел Детям — пока в разработке!\n\n"
        "Что будет:\n"
        "- Задания для смены\n"
        "- Фотографии со смены\n"
        "- Интерактивные активности"
    ),
    "partners": (
        "🚧 Раздел Партнёрам — пока в разработке!\n\n"
        "Что будет:\n"
        "- Информация для сотрудничества\n"
        "- Программы обмена\n"
        "- Важные контакты"
    ),
    "orgs": (
        "🚧 Раздел Организациям — пока в разработке!\n\n"
        "Что будет:\n"
        "- Документы\n"
        "- Специальные предложения\n"
        "- Правила внутреннего распорядка"
    )
}

async def router(update, context):
    query = update.callback_query
    data = query.data
    await query.answer()  # чтобы кнопка не зависала

    message = query.message

    # Универсальная функция для показа текста с sunny.jpg
    async def show_text_menu(text, keyboard):
        sunny_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../photos/sunny.jpg"))
        if not os.path.exists(sunny_path):
            await message.edit_text(text=text, reply_markup=keyboard)
            return
        if message.photo:
            await message.edit_media(
                media=InputMediaPhoto(open(sunny_path, "rb"), caption=text),
                reply_markup=keyboard
            )
        else:
            # если сообщение текстовое — превращаем в фото
            await message.edit_text(text=text, reply_markup=keyboard)  # без фото, если нет нужды

    # Главное меню
    if data == "main":
        await show_text_menu("Выберите раздел:", main_menu())

    # Меню "О нас"
    elif data == "about":
        await show_text_menu("О нас:", about_menu())

    # Конкретные люди в "О нас"
    elif data.startswith("about_"):
        photo_name = None
        caption_text = ""
        if data == "about_ivan":
            photo_name = "ivan.jpg"
            caption_text = "Иван — описание..."
        elif data == "about_maria":
            photo_name = "maria.jpg"
            caption_text = "Мария — описание..."
        elif data == "about_alexey":
            photo_name = "alexey.jpg"
            caption_text = "Алексей — описание..."

        if photo_name:
            photo_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../photos", photo_name))
            if not os.path.exists(photo_path):
                await show_text_menu("Фото не найдено!", back_to_about())
                return
            if message.photo:
                await message.edit_media(
                    media=InputMediaPhoto(open(photo_path, "rb"), caption=caption_text),
                    reply_markup=back_to_about()
                )
            else:
                await message.edit_text(caption_text, reply_markup=back_to_about())

    # Заглушки для остальных разделов
    elif data in DEVELOPMENT_TEXT:
        await show_text_menu(DEVELOPMENT_TEXT[data], back_to_main())
