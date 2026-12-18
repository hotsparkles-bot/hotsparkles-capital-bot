from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "YOUR_BOT_TOKEN"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["💬 Live Chat", "🌐 Website"],
        ["❓ Help", "📞 Contact Support"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "🏦 Welcome to HOTSPARKLES CAPITAL\n\n"
        "How can we help you today?\n\n"
        "For your security, never share passwords, PINs, "
        "card numbers, or verification codes.",
        reply_markup=reply_markup
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "💬 Live Chat":
        await update.message.reply_text(
            "💬 Connecting you with our support team. Please wait for assistance."
        )

    elif text == "🌐 Website":
        await update.message.reply_text(
            "🌐 Visit our website:\nhttps://cap.hotsparkles.com/"
        )

    elif text == "❓ Help":
        await update.message.reply_text(
            "❓ Please describe your issue and our support team will assist you."
        )

    elif text == "📞 Contact Support":
        await update.message.reply_text(
            "📞 Contact our support team through the official channels."
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, menu))

app.run_polling()
