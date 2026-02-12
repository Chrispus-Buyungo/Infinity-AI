from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters
from agent.controller import run_agent

TELEGRAM_TOKEN = "8575375226:AAF-AeTvtAXjlpnqLc7X17qfKLOKSokp4lw"


# Handle /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Nova is online 🚀")


# Handle normal messages
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    print("Received:", user_message)  # debug print

    await update.message.chat.send_action(action="typing")

    try:
        response = run_agent(user_message)
    except Exception as e:
        response = f"Error: {str(e)}"

    await update.message.reply_text(response)


def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Nova Telegram Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()