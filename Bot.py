from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters, CallbackQueryHandler

TOKEN = "8207945072:AAGUDtC9XRh5Ske4QgqRywmHwRZaTHUu17Y"

# Обработчик текстовых сообщений
async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Создаём кнопку
    keyboard = [
        [InlineKeyboardButton("Нажми меня", callback_data="press_me")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Вот кнопка, попробуй нажать:",
        reply_markup=reply_markup
    )

# Обработчик нажатий на кнопки
async def button_pressed(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()  # уведомление о нажатии (необязательно)

    if query.data == "press_me":
        # Меняем текст сообщения и кнопку
        keyboard = [
            [InlineKeyboardButton("Вы уверены, что хотите нажать?", callback_data="confirm")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.message.edit_text("я бот", reply_markup=reply_markup)

    elif query.data == "confirm":
        await query.message.edit_text("Нажата кнопка подтверждения ✅")

# Настройка бота
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.add_handler(CallbackQueryHandler(button_pressed))
app.run_polling()
