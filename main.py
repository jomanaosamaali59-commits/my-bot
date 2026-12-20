import os, random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

keyboard = [
    ["الختمه ✅"],
    ["اذكار ✅", "قران ✅"],
    ["اقتباسات", "شعر ✅"],
    ["قسم القيفيات ✅", "قسم الافتارات ✅"],
    ["كتب ✅", "ثريد ✅"],
    ["هيدرات", "جداريات ✅"],
    ["اغاني ✅", "اطربني ✅"],
]
markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

QURAN = ["﴿ أَلَا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ ﴾", "﴿ وَقُل رَّبِّ زِدْنِي عِلْمًا ﴾", "﴿ إِنَّ مَعَ الْعُسْرِ يُسْرًا ﴾"]
AZKAR = ["سبحان الله وبحمده، سبحان الله العظيم", "أستغفر الله العظيم وأتوب إليه", "لا إله إلا الله وحده لا شريك له"]
QUOTES = ["الهدوء قوة، مش ضعف.", "خليك لطيف، الدنيا مش مستاهلة.", "كل حاجة حلوة بتاخد وقت."]
POEMS = ["يا صاحبي، الدنيا دي رحلة.. خد منها الحلو وسيب الباقي", "القلب لو صفى، الدنيا كلها تصفى"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً بيكي في البوت بتاعك ✨\nاختاري من الزرارير تحت:", reply_markup=markup)

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    t = update.message.text
    if t == "الختمه ✅":
        await update.message.reply_text("📖 الختمة: هنبدأ مع بعض جزء كل يوم ❤️", reply_markup=markup)
    elif t == "قران ✅":
        await update.message.reply_text(random.choice(QURAN), reply_markup=markup)
    elif t == "اذكار ✅":
        await update.message.reply_text(random.choice(AZKAR), reply_markup=markup)
    elif t == "اقتباسات":
        await update.message.reply_text(random.choice(QUOTES), reply_markup=markup)
    elif t == "شعر ✅":
        await update.message.reply_text(random.choice(POEMS), reply_markup=markup)
    elif t == "قسم الافتارات ✅":
        await update.message.reply_text("🖼️ قسم الافتارات: قريب هنزل افتارات جديدة", reply_markup=markup)
    elif t == "قسم القيفيات ✅":
        await update.message.reply_text("✨ قسم القيفيات: قريب هنزل قيفيات جديدة كل يوم", reply_markup=markup)
    elif t == "ثريد ✅":
        await update.message.reply_text("🧵 ثريد النهاردة: أجمل حاجة في الدنيا إنك تلاقي حد يحبك زي ما انتي", reply_markup=markup)
    elif t == "كتب ✅":
        await update.message.reply_text("📚 كتاب النهاردة: فاتتني صلاة - كتاب حلو أوي، جربيه", reply_markup=markup)
    elif t == "جداريات ✅":
        await update.message.reply_text("🖼️ جداريات: قريب هنزل جداريات جديدة", reply_markup=markup)
    elif t == "هيدرات":
        await update.message.reply_text("🎨 هيدرات: قريب هنزل هيدرات جديدة", reply_markup=markup)
    elif t == "اغاني ✅":
        await update.message.reply_text("🎵 أغاني: ابعتي اسم الأغنية اللي عايزاها", reply_markup=markup)
    elif t == "اطربني ✅":
        await update.message.reply_text("🎶 اطربني: اسمعي دي 🎧", reply_markup=markup)
    else:
        await update.message.reply_text("اختاري من الزرارير تحت 👇", reply_markup=markup)

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
app.run_polling()
