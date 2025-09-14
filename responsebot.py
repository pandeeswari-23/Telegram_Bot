from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import wikipedia

BOT_TOKEN = "8460100521:AAEbDWBpe94RbkZtdglPDhO7UfO0RJ4vjqc"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Welcome! Type any word (e.g., 'list in python') and I'll try to explain it from Wikipedia.")


async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Hello {update.effective_user.first_name} 👋")


async def explain(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()
    try:
        summary = wikipedia.summary(query, sentences=2) 
        await update.message.reply_text(f"📖 {summary}")
    except Exception as e:
        await update.message.reply_text("❌ Sorry, I couldn't find an explanation for that.")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("hello", hello))

    
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, explain))

    print("🤖 Bot is running... Try typing: list in python, tuple in python, OOP, AI etc.")
    app.run_polling()

if __name__ == "__main__":
    main()

