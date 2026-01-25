from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    MessageHandler,
    filters,
)

from handlers.start import start
from handlers.router import router
from config import TOKEN

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, start))
app.add_handler(CallbackQueryHandler(router))

app.run_polling()
