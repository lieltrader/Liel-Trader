from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
import os

TOKEN = os.getenv("8146402476:AAGrrfmGv5oCJGFU9W-TQLROHyao08d482Q")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("💬 Conversar comigo", url="https://t.me/danieljrtv")
        ],
        [
            InlineKeyboardButton("📈 Cadastrar na corretora", url="https://novaabinary.com")
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Olá! Escolha uma das opções abaixo 👇",
        reply_markup=reply_markup
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Bot rodando...")
app.run_polling()