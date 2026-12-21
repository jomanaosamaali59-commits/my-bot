import os, random, json, urllib.request, urllib.parse
from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
TOKEN = os.getenv("BOT_TOKEN")
DEV_NAME = ". ⤷𓏺𓏺𝐉𝐞𝐬𝐬𝐢𝐞"
DEV_USER = "@Aa_JUST_Me"
DEV_BIO = "❣️صلاتك اولا ثم اطلب من الله ما شئت"
DEV_PHOTO = "https://picsum.photos/600/800?random=99"
DEV_CHANNEL = "https://t.me/JenoBoot"
QURAN = ["https://cdn.islamic.network/quran/audio/128/ar.alafasy/1.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/2.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/18.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/36.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/55.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/67.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/78.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/112.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/113.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/114.mp3"]
AZKAR = ["اللهم صل وسلم على نبينا محمد","سبحان الله وبحمده سبحان الله العظيم","استغفر الله العظيم واتوب اليه"]
AD3YA = ["اللهم ارزقني راحة البال","اللهم اجبر قلبي جبرا يليق بعظمتك","يا رب حقق لي ما اتمناه","اللهم اني اسألك الجنة"]
AZKAR_SABAH = ["اصبحنا واصبح الملك لله","اللهم بك اصبحنا وبك امسينا","اية الكرسي - الله لا اله الا هو الحي القيوم"]
AZKAR_MASA = ["امسينا وامسى الملك لله","اللهم بك امسينا وبك اصبحنا","اية الكرسي - الله لا اله الا هو الحي القيوم"]
SHE3R = ["تصدق اني من الدنيا برد دمي","عيناك ليال صيفية"]
EQTBSAT = ["لا شيء اجمل من ان تكون بخير","روحي وما ملكت يداك فداه"]
ANIME_QUOTES = ["لا تستسلم ابدا مهما كان الامر صعبا","القوة الحقيقية تأتي من حماية من تحبهم","سأصبح الهوكاجي يوما ما"]
MASHHUR_QUOTES = ["النجاح ليس صدفة، النجاح تعب","خليك دايما واثقة في نفسك","احلمي كبير واشتغلي اكتر"]
CELEBS = ["Tamer Hosny","Amr Diab","Mohamed Ramadan","Sherine","Nancy Ajram","Elissa","Ahmed Ezz","Mona Zaki","BTS","BLACKPINK","Jungkook","Taylor Swift","Cristiano Ronaldo","Lionel Messi","Selena Gomez","Ariana Grande"]
GAMES_LIST = ["لعبة الاسئلة - دوسي لعبة","لعبة خمن الرقم - اختاري رقم من 1 لـ 10 وانا هخمن","لعبة حظك اليوم - دوسي حظك"]
HEDRAT = ["https://picsum.photos/1080/1920?random=1","https://picsum.photos/1080/1920?random=2"]
GADARIAT = ["كبرت يا امي واصبحت ابكي دون علمك","الحمدلله على كل حال"]
AFT_BANAT = ["https://picsum.photos/1080/1080?random=11","https://picsum.photos/1080/1080?random=12"]
AFT_AYAL = ["https://picsum.photos/400/500?random=14"]
AFT_TATQIM = ["https://picsum.photos/500/500?random=16"]
AFT_ANIME = ["https://picsum.photos/500/500?random=18"]
AFT_FANANIN = ["https://picsum.photos/500/500?random=20"]
AFT_KPOP = ["https://picsum.photos/500/500?random=21"]
QIF_KPOP = ["https://picsum.photos/400/400?random=30"]
QIF_ATFAL = ["https://picsum.photos/400/400?random=32"]
QIF_ROM = ["https://picsum.photos/400/400?random=33"]
QIF_KOXAL = ["https://picsum.photos/400/400?random=35"]
QIF_AYAL = ["https://picsum.photos/400/400?random=36"]
QIF_BANAT = ["https://picsum.photos/400/400?random=37"]
EDIT = ["https://picsum.photos/500/600?random=40"]
MEMES = ["https://picsum.photos/500/400?random=42"]
AGHANI = ["https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-6.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-7.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-9.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-10.mp3"]
ATRBNE = ["https://www.soundhelix.com/examples/mp3/SoundHelix-Song-11.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-12.mp3"]
KOTOB = ["https://www.w3.org/WAI/ER/tests/xhtml/testsuite/resources/pdf/dummy.pdf"]
THREAD = ["https://www.w3.org/WAI/ER/tests/xhtml/testsuite/resources/pdf/dummy.pdf"]
QASAS = ["https://www.w3.org/WAI/ER/tests/xhtml/testsuite/resources/pdf/dummy.pdf"]
AFLAM = ["فيلم البحث عن السعادة - فيلم حلو اوي","فيلم انترستيلر - من اجمل الافلام"]
QUESTIONS = [{"q":"ما هي اول سورة نزلت في القرآن؟","a":"العلق","opts":["الفاتحة","العلق","البقرة"]},{"q":"كم عدد سور القرآن؟","a":"114","opts":["110","114","120"]},{"q":"من هو اول نبي؟","a":"ادم","opts":["نوح","ادم","ابراهيم"]}]
DATA = {"📖 قرآن":QURAN,"🤲 اذكار":AZKAR,"🕌 أدعية":AD3YA,"🌅 اذكار الصباح":AZKAR_SABAH,"🌙 اذكار المساء":AZKAR_MASA,"✍️ شعر":SHE3R,"💬 اقتباسات":EQTBSAT,"💬 اقتباسات انمي":ANIME_QUOTES,"💫 اقتباسات مشاهير":MASHHUR_QUOTES,"🎮 العاب":GAMES_LIST,"📚 كتب":KOTOB,"🧵 ثريد":THREAD,"🖼️ هيدرات":HEDRAT,"🖌️ جداريات":GADARIAT,"🎵 اغاني":AGHANI,"🎧 اطربني":ATRBNE,"🎬 افلام":AFLAM,"📖 قصص":QASAS,"🎨 ايدت":EDIT,"😂 ميمز":MEMES,"👧 افتارات بنات":AFT_BANAT,"👦 افتارات عيال":AFT_AYAL,"💞 افتارات تطقيم":AFT_TATQIM,"🎌 افتارات انمي":AFT_ANIME,"🌟 افتارات فنانين":AFT_FANANIN,"🎤 افتارات كيبوب":AFT_KPOP,"💜 قيفات كيبوب":QIF_KPOP,"👶 قيفات اطفال":QIF_ATFAL,"❤️ قيفات رومانسيه":QIF_ROM,"😂 قيفات كوكسال":QIF_KOXAL,"👦 قيفات عيال":QIF_AYAL,"👧 قيفات بنات":QIF_BANAT}
ALL_BUTTONS = ["📖 الختمه","البدء من جديد","استئناف الختمه","👩‍💻 المطور","المطور","مطور","🎮 العاب","🎌 انمي","🌟 مشاهير","🎲 لعبة اسئلة","🔮 حظك اليوم","🎲 خمن الرقم","قسم القيفات","قسم الافتارات","الرجوع","رفع ادمن","تنزيل ادمن"] + list(DATA.keys()) + ["💜 قيفات كيبوب","👶 قيفات اطفال","❤️ قيفات رومانسيه","😂 قيفات كوكسال","👦 قيفات عيال","👧 قيفات بنات","👦 افتارات عيال","👧 افتارات بنات","💞 افتارات تطقيم","🌟 افتارات فنانين","🎤 افتارات كيبوب","🎌 افتارات انمي","🌟 مشاهير","💫 اقتباسات مشاهير","🎌 انمي","💬 اقتباسات انمي"]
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
            data = json.loads(r.read().decode())
            return data["url"]
    except:
        return "https://picsum.photos/500/700?random=101"
def get_celeb_pic():
    name = random.choice(CELEBS)
    try:
        q = urllib.parse.quote(name)
        url = f"https://en.wikipedia.org/w/api.php?action=query&titles={q}&prop=pageimages&format=json&pithumbsize=1000&origin=*"
        with urllib.request.urlopen(url) as r:
            data = json.loads(r.read().decode())
            pages = data["query"]["pages"]
            for p in pages.values():
                if "thumbnail" in p:
                    return p["thumbnail"]["source"]
    except:
        pass
    return "https://picsum.photos/1080/1080?random=201"
def main_kb():
    return ReplyKeyboardMarkup([["📖 الختمه"],["📖 قرآن","🤲 اذكار"],["🕌 أدعية","🌅 اذكار الصباح"],["🌙 اذكار المساء","✍️ شعر"],["🎮 العاب","🎌 انمي"],["🌟 مشاهير","💬 اقتباسات"],["قسم الافتارات","قسم القيفات"],["🧵 ثريد","📚 كتب"],["🖼️ جداريات","🖌️ هيدرات"],["🎧 اطربني","🎵 اغاني"],["📖 قصص","🎬 افلام"],["😂 ميمز","🎨 ايدت"],["👩‍💻 المطور"]], resize_keyboard=True)
def change_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton("⏮ السابق", callback_data="prev"), InlineKeyboardButton("🔄 تغيير", callback_data="change"), InlineKeyboardButton("التالي ⏭", callback_data="next")]])
def khatma_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton("⏮ السابق", callback_data="khatma_prev"), InlineKeyboardButton("التالي ⏭", callback_data="khatma_next")]])
def qif_kb():
    return ReplyKeyboardMarkup([["💜 قيفات كيبوب","👶 قيفات اطفال"],["❤️ قيفات رومانسيه","😂 قيفات كوكسال"],["👦 قيفات عيال","👧 قيفات بنات"],["الرجوع"]], resize_keyboard=True)
def aft_kb():
    return ReplyKeyboardMarkup([["👦 افتارات عيال","👧 افتارات بنات"],["💞 افتارات تطقيم","🌟 افتارات فنانين"],["🎤 افتارات كيبوب","🎌 افتارات انمي"],["الرجوع"]], resize_keyboard=True)
def games_kb():
    return ReplyKeyboardMarkup([["🎲 لعبة اسئلة","🔮 حظك اليوم"],["🎲 خمن الرقم"],["الرجوع"]], resize_keyboard=True)
def anime_kb():
    return ReplyKeyboardMarkup([["🎌 انمي","💬 اقتباسات انمي"],["🎌 افتارات انمي"],["الرجوع"]], resize_keyboard=True)
def mashhur_kb():
    return ReplyKeyboardMarkup([["🌟 مشاهير","💫 اقتباسات مشاهير"],["الرجوع"]], resize_keyboard=True)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat.type in ["group","supergroup"]:
        await update.message.reply_text("اهلا بيكم في الجروب، صلوا على النبي واختاروا من الازرار", reply_markup=main_kb())
    else:
        await update.message.reply_photo(photo="https://picsum.photos/600/400?random=99", caption="اهلا بيكي في بوتنا صلى على النبي واختاري من الازرار", reply_markup=main_kb())
async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        name = member.first_name or "عضو جديد"
        await update.message.reply_text("اهلا بيك يا " + name + " نورت الجروب، صلى على النبي")
async def send_cat(update, cat, chat_id=None):
    chat_id = chat_id or update.message.chat.id
    last_cat[chat_id] = cat
    if cat in ["🎌 انمي","🎌 افتارات انمي"]:
        pic = get_anime_pic()
        await update.effective_message.reply_photo(photo=pic, caption="دوسي تغيير هيجيلك صورة انمي تانية", reply_markup=change_kb())
        return
    if cat == "🌟 مشاهير":
        pic = get_celeb_pic()
        await update.effective_message.reply_photo(photo=pic, caption="دوسي تغيير هيجيلك مشهور تاني", reply_markup=change_kb())
        return
    item = random.choice(DATA[cat])
    if cat in ["📖 قرآن","🎵 اغاني","🎧 اطربني"]:
        await update.effective_message.reply_voice(voice=item, caption="دوسي تغيير هيجيلك سورة / اغنية تانية", reply_markup=change_kb())
    elif cat in ["📚 كتب","🧵 ثريد","📖 قصص"]:
        await update.effective_message.reply_document(document=item, caption="دوسي تغيير", reply_markup=change_kb())
    elif cat in ["🖼️ هيدرات","🎨 ايدت","😂 ميمز","👧 افتارات بنات","👦 افتارات عيال","💞 افتارات تطقيم","🌟 افتارات فنانين","🎤 افتارات كيبوب","💜 قيفات كيبوب","👶 قيفات اطفال","❤️ قيفات رومانسيه","😂 قيفات كوكسال","👦 قيفات عيال","👧 قيفات بنات"]:
        await update.effective_message.reply_photo(photo=item, caption="دوسي تغيير هيجيلك واحدة تانية", reply_markup=change_kb())
    else:
        await update.effective_message.reply_text(item, reply_markup=change_kb())
async def send_khatma_page(update, chat_id):
    p = user_page.get(chat_id, 1)
    if p < 1:
        p = 1
    if p > 604:
        p = 604
    user_page[chat_id] = p
    save_khatma()
    await update.effective_message.reply_photo(photo=f"https://cdn.islamic.network/quran/images/{p}.png", caption=f"صفحة {p} من 604 - استمري", reply_markup=khatma_kb())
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
        await update.message.reply_text("الختمه - اختاري", reply_markup=ReplyKeyboardMarkup([["البدء من جديد","استئناف الختمه"],["الرجوع"]], resize_keyboard=True))
    elif t == "البدء من جديد":
        user_page[chat_id] = 1
        save_khatma()
        await send_khatma_page(update, chat_id)
    elif t == "استئناف الختمه":
        await send_khatma_page(update, chat_id)
    elif t in ["👩‍💻 المطور","المطور","مطور"]:
        await update.message.reply_photo(photo=DEV_PHOTO, caption="👑 مطور البوت | Name: " + DEV_NAME + " | User Name: " + DEV_USER + " | Bio: " + DEV_BIO)
    elif t == "رفع ادمن":
        if not update.message.reply_to_message:
            await update.message.reply_text("ردي على رسالة الشخص واكتبي رفع ادمن")
            return
        try:
            user_id = update.message.reply_to_message.from_user.id
            await context.bot.promote_chat_member(chat_id, user_id, can_manage_chat=True, can_delete_messages=True, can_invite_users=True, can_restrict_members=True, can_pin_messages=True)
            await update.message.reply_text("تم رفعه ادمن")
        except:
            await update.message.reply_text("مش قادر ارفعه، لازم البوت يكون ادمن وعنده صلاحية رفع ادمن")
    elif t == "تنزيل ادمن":
        if not update.message.reply_to_message:
            await update.message.reply_text("ردي على رسالة الشخص واكتبي تنزيل ادمن")
            return
        try:
            user_id = update.message.reply_to_message.from_user.id
            await context.bot.promote_chat_member(chat_id, user_id, can_manage_chat=False, can_delete_messages=False, can_invite_users=False, can_restrict_members=False, can_pin_messages=False)
            await update.message.reply_text("تم تنزيله من الادمن")
        except:
            await update.message.reply_text("مش قادر انزله، لازم البوت يكون ادمن")
    elif t == "🎮 العاب":
        await update.message.reply_text("اختاري لعبة", reply_markup=games_kb())
    elif t == "🎌 انمي":
        await update.message.reply_text("قسم الانمي", reply_markup=anime_kb())
    elif t == "🌟 مشاهير":
        await update.message.reply_text("قسم المشاهير", reply_markup=mashhur_kb())
    elif t == "🎲 لعبة اسئلة":
        await send_quiz(update, chat_id)
    elif t == "🔮 حظك اليوم":
        h = random.choice(["يومك هيكون حلو اوي","هتسمعي خبر حلو النهاردة","خليكي متفائلة","هتضحكي كتير النهاردة"])
        await update.message.reply_text("حظك اليوم: " + h, reply_markup=change_kb())
    elif t == "🎲 خمن الرقم":
        await update.message.reply_text("انا اخترت رقم من 1 لـ 10، اكتبي رقم وشوفي هتخمني صح ولا لأ")
    elif t == "قسم القيفات":
        await update.message.reply_text("قسم القيفات - اختاري", reply_markup=qif_kb())
    elif t == "قسم الافتارات":
        await update.message.reply_text("قسم الافتارات - اختاري", reply_markup=aft_kb())
    elif t == "الرجوع":
        await update.message.reply_text("اختاري من الازرار", reply_markup=main_kb())
    elif t in DATA:
        await send_cat(update, t)
    else:
        if not is_group:
            await update.message.reply_text("اختاري من الازرار", reply_markup=main_kb())
async def on_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    chat_id = q.message.chat.id
    data = q.data
    if data in ["change","next","prev"]:
        cat = last_cat.get(chat_id, "📖 قرآن")
        await send_cat(update, cat, chat_id)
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
            await q.message.reply_text("صح برافو عليكي")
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
    
