import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

keyboard = [
    ["أهلاً 👋", "مساعدة ❓"],
    ["معلومات ℹ️", "تواصل معنا 📞"]
]
markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً بيكي في البوت بتاعك ❤️\nاختاري من الزراير تحت:", reply_markup=markup)

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if "أهلاً" in text:
        await update.message.reply_text("أهلاً بيكي نورتينا 🥰")
    elif "مساعدة" in text:
        await update.message.reply_text("اكتبي أي حاجة وأنا هرد عليكي ❤️")
    elif "معلومات" in text:
        await update.message.reply_text("ده بوت تجريبي معمول على Render")
    elif "تواصل" in text:
        await update.message.reply_text("ابعتي رسالتك هنا وهنرد عليكي")
    else:
        await update.message.reply_text(f"وصلتني رسالتك: {text}")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
app.run_polling()
