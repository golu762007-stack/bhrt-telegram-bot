from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = "8268764013:AAEcRZwryJeWqyQxRuDGAT82UKy82QNySEA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ Bot live hai!\n\nCommands:\n/start - Check bot\n/help - Help"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Ye basic Telegram bot hai. Sab sahi chal raha hai 👍")

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_cmd))

print("🤖 Bot running...")
app.run_polling()