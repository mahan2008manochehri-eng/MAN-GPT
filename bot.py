import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 👋\n"
        "به ربات MAN-GPT خوش آمدی 🤖\n"
        "من آماده پاسخگویی هستم.\n"
        "برای راهنما /help را بفرست."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "دستورات ربات:\n"
        "/start - شروع ربات\n"
        "/help - راهنما\n"
        "/about - درباره ربات"
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "من MAN-GPT هستم 🤖\n"
        "یک ربات تلگرامی ساخته‌شده با پایتون."
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text

    if message:
        await update.message.reply_text(
            "پیامت رو دریافت کردم:\n" + message
        )

async def error_handler(update, context):
    logging.error("خطا: %s", context.error)

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN تنظیم نشده است!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, reply)
    )

    app.add_error_handler(error_handler)

    print("MAN-GPT روشن شد!")
    app.run_polling()

if __name__ == "__main__":
    main()
