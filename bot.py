from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import openai

# --- अपने टोकन यहाँ डालो ---
TELEGRAM_TOKEN = "8368461118:AAGOJMK4UPJRSmWqNgGcAs1iNV9eP2KihOo"  # BotFather से मिला टोकन
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"      # OpenAI से मिला API key

openai.api_key = OPENAI_API_KEY

# /start कमांड
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! मैं आपका AI बॉट हूँ, कुछ भी पूछिए।")

# मैसेज हैंडलर
async def respond(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    # OpenAI से जवाब लेना
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # या gpt-4
            messages=[{"role": "user", "content": user_message}],
        )
        ai_reply = response.choices[0].message["content"]
    except Exception as e:
        ai_reply = "माफ़ करना, अभी मैं जवाब नहीं दे पा रहा।"

    await update.message.reply_text(ai_reply)

# Main function
def main():
    app = ApplicationBuilder().token(8368461118:AAGOJMK4UPJRSmWqNgGcAs1iNV9eP2KihOo).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, respond))

    app.run_polling()

if __name__ == '__main__':
    main()
