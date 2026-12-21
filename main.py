import os, random, json, urllib.request, urllib.parse
from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")

# ===== بيانات المطور =====
DEV_NAME = "Jessie"
DEV_USER = "@Aa_JUST_Me"
DEV_BIO = "صلاتك اولا ثم اطلب من الله ما شئت"
DEV_ID = 0  # حطي ID بتاعك من @userinfobot عشان صورتك تظهر
DEV_PHOTO = "https://cdn.pixabay.com/photo/2015/10/05/22/37/blank-profile-picture-973460_1280.png"
DEV_CHANNEL = "https://t.me/JenoBoot"

# ===== قرآن =====
QURAN = ["https://cdn.islamic.network/quran/audio/128/ar.alafasy/1.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/36.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/55.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/67.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/112.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/113.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/114.mp3"]
AZKAR = ["اللهم صل وسلم على نبينا محمد","سبحان الله وبحمده سبحان الله العظيم","استغفر الله العظيم واتوب اليه"]
AD3YA = ["اللهم ارزقني راحة البال","اللهم اجبر قلبي جبرا يليق بعظمتك","يا رب حقق لي ما اتمناه"]
SHE3R = ["عيناك ليال صيفية","تصدق اني من الدنيا برد دمي"]
EQTBSAT = ["لا شيء اجمل من ان تكون بخير","روحي وما ملكت يداك فداه"]
ANIME_QUOTES = ["لا تستسلم ابدا مهما كان الامر صعبا","القوة الحقيقية تأتي من حماية من تحبهم"]
MASHHUR_QUOTES = ["النجاح ليس صدفة، النجاح تعب","خليك دايما واثقة في نفسك"]
CELEBS = ["Tamer Hosny","Amr Diab","Mohamed Ramadan","Sherine","Nancy Ajram","Elissa","Ahmed Ezz","Mona Zaki","BTS","BLACKPINK","Taylor Swift","Cristiano Ronaldo","Lionel Messi","Selena Gomez"]
AGHANI = ["https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3"]
AFLAM = ["فيلم البحث عن السعادة - فيلم حلو اوي","فيلم انترستيلر - من اجمل الافلام"]
QUESTIONS = [{"q":"ما هي اول سورة نزلت في القرآن؟","a":"العلق","opts":["الفاتحة","العلق","البقرة"]},{"q":"كم عدد سور القرآن؟","a":"114","opts":["110","114","120"]}]

DATA = {"📖 قرآن":QURAN,"🤲 اذكار":AZKAR,"🕌 أدعية":AD3YA,"✍️ شعر":SHE3R,"💬 اقتباسات":EQTBSAT,"💬 اقتباسات انمي":ANIME_QUOTES,"💫 اقتباسات مشاهير":MASHHUR_QUOTES,"🎵 اغاني":AGHANI,"🎬 افلام":AFLAM}
ALL_BUTTONS = ["📖 الختمه","البدء من جديد","استئناف الختمه","👩‍💻 المطور","المطور","مطور","🎮 العاب","🎌 انمي","🌟 مشاهير","🎲 لعبة اسئلة","🔮 حظك اليوم","قسم القيفات","قسم الافتارات","الرجوع","رفع ادمن","تنزيل ادمن"] + list(DATA.keys())

last_cat = {}
user_page = {}
quiz_state = {}
try:
    with open("khatma.json","r") as f:
        user_page = {int(k):v for k,v in json.load(f).items()}
except:
    user_page = {}
def save_khatma():
    try:
        with open("khatma.json","w") as f:
            json.dump(user_page,f)
    except:
        pass
def get_anime_pic():
    try:
        with urllib.request.urlopen("https://api.waifu.pics/sfw/waifu") as r:
            return json.loads(r.read().decode())["url"]
    except:
        return "https://cdn.waifu.pics/waifu.jpg"
def get_celeb_pic():
    name = random.choice(CELEBS)
    try:
        q = urllib.parse.quote(name)
        url = f"https://en.wikipedia.org/w/api.php?action=query&titles={q}&prop=pageimages&format=json&pithumbsize=1000&origin=*"
        with urllib.request.urlopen(url) as r:
            data = json.loads(r.read().decode())
            for p in data["query"]["pages"].values():
                if "thumbnail" in p:
                    return p["thumbnail"]["source"]
    except:
        pass
    return "https://picsum.photos/800/800?random=201"

def main_kb():
    return ReplyKeyboardMarkup([["📖 الختمه"],["📖 قرآن","🤲 اذكار"],["🕌 أدعية","✍️ شعر"],["🎮 العاب","🎌 انمي"],["🌟 مشاهير","💬 اقتباسات"],["قسم الافتارات","قسم القيفات"],["🎵 اغاني","🎬 افلام"],["👩‍💻 المطور"]], resize_keyboard=True)
def change_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔄 تغيير", callback_data="change")]])
def khatma_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton("⏮ السابق", callback_data="khatma_prev"), InlineKeyboardButton("التالي ⏭", callback_data="khatma_next")]])
def games_kb():
    return ReplyKeyboardMarkup([["🎲 لعبة اسئلة","🔮 حظك اليوم"],["الرجوع"]], resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("اهلا بيكي في بوت Geno 🤍\nصلي على النبي واختاري من الازرار", reply_markup=main_kb())

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for m in update.message.new_chat_members:
        await update.message.reply_text("اهلا بيك يا " + (m.first_name or "عضو جديد") + " نورت الجروب 🤍")

async def send_cat(update, cat):
    chat_id = update.effective_message.chat.id
    last_cat[chat_id] = cat
    if cat == "🎌 انمي":
        await update.effective_message.reply_photo(photo=get_anime_pic(), caption="صورة انمي 🤍\nدوسي تغيير هيجيلك واحدة تانية", reply_markup=change_kb())
        return
    if cat == "🌟 مشاهير":
        await update.effective_message.reply_photo(photo=get_celeb_pic(), caption="دوسي تغيير هيجيلك مشهور تاني", reply_markup=change_kb())
        return
    item = random.choice(DATA[cat])
    if cat in ["📖 قرآن","🎵 اغاني"]:
        await update.effective_message.reply_voice(voice=item, caption="دوسي تغيير", reply_markup=change_kb())
    else:
        await update.effective_message.reply_text(item, reply_markup=change_kb())

async def send_khatma_page(update, chat_id):
    p = user_page.get(chat_id, 1)
    p = max(1, min(604, p))
    user_page[chat_id] = p
    save_khatma()
    await update.effective_message.reply_photo(photo=f"https://cdn.islamic.network/quran/images/{p}.png", caption=f"صفحة {p} من 604 🤍", reply_markup=khatma_kb())

async def send_quiz(update, chat_id):
    q = random.choice(QUESTIONS)
    quiz_state[chat_id] = q["a"]
    kb = InlineKeyboardMarkup([[InlineKeyboardButton(o, callback_data=f"quiz_{o}") for o in q["opts"]]])
    await update.effective_message.reply_text("سؤال: " + q["q"], reply_markup=kb)

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    t = update.message.text
    chat_id = update.message.chat.id
    is_group = update.message.chat.type in ["group","supergroup"]
    if is_group and t not in ALL_BUTTONS:
        return
    if t == "📖 الختمه":
        await update.message.reply_text("الختمه 🤍", reply_markup=ReplyKeyboardMarkup([["البدء من جديد","استئناف الختمه"],["الرجوع"]], resize_keyboard=True))
    elif t == "البدء من جديد":
        user_page[chat_id] = 1
        save_khatma()
        await send_khatma_page(update, chat_id)
    elif t == "استئناف الختمه":
        await send_khatma_page(update, chat_id)
    elif t in ["👩‍💻 المطور","المطور","مطور"]:
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("👑 مطور البوت", url="https://t.me/Aa_JUST_Me")],[InlineKeyboardButton("📢 قناة السورس", url=DEV_CHANNEL)]])
        cap = "👑 مطور البوت\n\nName: " + DEV_NAME + "\nUser Name: " + DEV_USER + "\nBio: " + DEV_BIO
        try:
            if DEV_ID != 0:
                photos = await context.bot.get_user_profile_photos(DEV_ID, limit=1)
                if photos.total_count > 0:
                    await update.message.reply_photo(photo=photos.photos[0][-1].file_id, caption=cap, reply_markup=kb)
                    return
            await update.message.reply_photo(photo=DEV_PHOTO, caption=cap, reply_markup=kb)
        except:
            await update.message.reply_photo(photo=DEV_PHOTO, caption=cap, reply_markup=kb)
    elif t == "رفع ادمن":
        if not update.message.reply_to_message:
            await update.message.reply_text("ردي على رسالة الشخص واكتبي رفع ادمن")
            return
        try:
            await context.bot.promote_chat_member(chat_id, update.message.reply_to_message.from_user.id, can_manage_chat=True, can_delete_messages=True, can_invite_users=True, can_restrict_members=True, can_pin_messages=True)
            await update.message.reply_text("تم رفعه ادمن ✅")
        except:
            await update.message.reply_text("مش قادر ارفعه، لازم البوت يكون ادمن")
    elif t == "تنزيل ادمن":
        if not update.message.reply_to_message:
            await update.message.reply_text("ردي على رسالة الشخص واكتبي تنزيل ادمن")
            return
        try:
            await context.bot.promote_chat_member(chat_id, update.message.reply_to_message.from_user.id, can_manage_chat=False, can_delete_messages=False, can_invite_users=False, can_restrict_members=False, can_pin_messages=False)
            await update.message.reply_text("تم تنزيله ✅")
        except:
            await update.message.reply_text("مش قادر انزله")
    elif t == "🎮 العاب":
        await update.message.reply_text("اختاري لعبة", reply_markup=games_kb())
    elif t == "🎲 لعبة اسئلة":
        await send_quiz(update, chat_id)
    elif t == "🔮 حظك اليوم":
        await update.message.reply_text("حظك اليوم: " + random.choice(["يومك هيكون حلو اوي","هتسمعي خبر حلو النهاردة","خليكي متفائلة"]), reply_markup=change_kb())
    elif t == "الرجوع":
        await update.message.reply_text("اختاري من الازرار", reply_markup=main_kb())
    elif t in DATA:
        await send_cat(update, t)
    elif t in ["🎌 انمي","🌟 مشاهير"]:
        await send_cat(update, t)
    else:
        if not is_group:
            await update.message.reply_text("اختاري من الازرار", reply_markup=main_kb())

async def on_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    chat_id = q.message.chat.id
    data = q.data
    if data == "change":
        cat = last_cat.get(chat_id, "📖 قرآن")
        await send_cat(update, cat)
    elif data == "khatma_next":
        user_page[chat_id] = user_page.get(chat_id, 1) + 1
        save_khatma()
        await send_khatma_page(update, chat_id)
    elif data == "khatma_prev":
        user_page[chat_id] = user_page.get(chat_id, 1) - 1
        save_khatma()
        await send_khatma_page(update, chat_id)
    elif data.startswith("quiz_"):
        ans = data.replace("quiz_", "")
        correct = quiz_state.get(chat_id, "")
        if ans == correct:
            await q.message.reply_text("صح برافو عليكي ✅")
        else:
            await q.message.reply_text("غلط، الصح هو " + correct)
        await send_quiz(update, chat_id)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
    app.add_handler(CallbackQueryHandler(on_cb))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    app.run_polling()
if __name__ == "__main__":
    main()
    
