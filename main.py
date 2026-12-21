import os, random
from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")

# ===== قرآن فويس =====
QURAN = ["https://cdn.islamic.network/quran/audio/128/ar.alafasy/1.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/36.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/67.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/112.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/18.mp3","https://cdn.islamic.network/quran/audio/128/ar.alafasy/55.mp3"]
AZKAR = ["اللهم صل وسلم على نبينا محمد عدد ما ذكره الذاكرون وعدد ما غفل عن ذكره الغافلون","سبحان الله وبحمده سبحان الله العظيم","أستغفر الله العظيم وأتوب إليه","لا إله إلا الله وحده لا شريك له"]
SHE3R = ["تصدق اني من الدنيا برد دمي\nواكثر ما لا مشاعر خافقي منه","عيناك ليال صيفية ورؤاي وشوقي وغرامي","أحبك فوق ما يتصور الحب"]
EQTBSAT = ["لا شيء أجمل من أن تكون بخير","روحي وما ملكت يداك فداه\nوطني الحبيب وهل أحب سواه","اللي يبيعك بيعه ولا تندم عليه"]
# ===== صور جاهزة - هتبعت صور بجد =====
HEDRAT = ["https://picsum.photos/500/800?random=1","https://picsum.photos/500/800?random=2","https://picsum.photos/500/800?random=3"]
GADARIAT = ["كبرت يا أمي وأصبحت أبكي دون علمك","الحمدلله على كل حال","اللهم اجبر قلبي"]
AFT_BANAT = ["https://picsum.photos/500/500?random=11","https://picsum.photos/500/500?random=12","https://picsum.photos/500/500?random=13"]
AFT_AYAL = ["https://picsum.photos/400/500?random=14","https://picsum.photos/400/500?random=15"]
AFT_TATQIM = ["https://picsum.photos/500/500?random=16","https://picsum.photos/500/500?random=17"]
AFT_ANIME = ["https://picsum.photos/500/500?random=18","https://picsum.photos/500/500?random=19"]
AFT_FANANIN = ["https://picsum.photos/500/500?random=20"]
AFT_KPOP = ["https://picsum.photos/500/500?random=21","https://picsum.photos/500/500?random=22"]
QIF_KPOP = ["https://picsum.photos/400/400?random=30","https://picsum.photos/400/400?random=31"]
QIF_ATFAL = ["https://picsum.photos/400/400?random=32"]
QIF_ROM = ["https://picsum.photos/400/400?random=33","https://picsum.photos/400/400?random=34"]
QIF_KOXAL = ["https://picsum.photos/400/400?random=35"]
QIF_AYAL = ["https://picsum.photos/400/400?random=36"]
QIF_BANAT = ["https://picsum.photos/400/400?random=37"]
EDIT = ["https://picsum.photos/500/600?random=40","https://picsum.photos/500/600?random=41"]
MEMES = ["https://picsum.photos/500/400?random=42","https://picsum.photos/500/400?random=43"]
# ===== فويسات وكتب جاهزة =====
AGHANI = ["https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3"]
ATRBNE = ["https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3","https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3"]
KOTOB = ["https://www.w3.org/WAI/ER/tests/xhtml/testsuite/resources/pdf/dummy.pdf"]
THREAD = ["https://www.w3.org/WAI/ER/tests/xhtml/testsuite/resources/pdf/dummy.pdf"]
QASAS = ["https://www.w3.org/WAI/ER/tests/xhtml/testsuite/resources/pdf/dummy.pdf"]
AFLAM = ["فيلم: البحث عن السعادة\nفيلم حلو أوي، اتفرجي عليه 💕","فيلم: انترستيلر\nمن أجمل الأفلام"]

DATA = {"قرآن":QURAN,"اذكار":AZKAR,"شعر":SHE3R,"اقتباسات":EQTBSAT,"كتب":KOTOB,"ثريد":THREAD,"هيدرات":HEDRAT,"جداريات":GADARIAT,"اغاني":AGHANI,"اطربني":ATRBNE,"افلام":AFLAM,"قصص":QASAS,"ايدت":EDIT,"ميمز":MEMES,"افتارات بنات":AFT_BANAT,"افتارات عيال":AFT_AYAL,"افتارات تطقيم":AFT_TATQIM,"افتارات انمي":AFT_ANIME,"افتارات فنانين":AFT_FANANIN,"افتارات كيبوب":AFT_KPOP,"قيفات كيبوب":QIF_KPOP,"قيفات اطفال":QIF_ATFAL,"قيفات رومانسيه":QIF_ROM,"قيفات كوكسال":QIF_KOXAL,"قيفات عيال":QIF_AYAL,"قيفات بنات":QIF_BANAT}

last_cat = {}
user_page = {}

def main_kb():
    return ReplyKeyboardMarkup([["الختمه"],["قرآن","اذكار"],["شعر","اقتباسات"],["قسم الافتارات","قسم القيفات"],["ثريد","كتب"],["جداريات","هيدرات"],["اطربني","اغاني"],["قصص","افلام"],["ميمز","ايدت"]], resize_keyboard=True)

def change_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton("تغيير", callback_data="change")]])

def qif_kb():
    return ReplyKeyboardMarkup([["قيفات كيبوب","قيفات اطفال"],["قيفات رومانسيه","قيفات كوكسال"],["قيفات عيال","قيفات بنات"],["الرجوع"]], resize_keyboard=True)

def aft_kb():
    return ReplyKeyboardMarkup([["افتارات عيال","افتارات بنات"],["افتارات تطقيم","افتارات فنانين"],["افتارات كيبوب","افتارات انمي"],["الرجوع"]], resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("صلى على النبي ❣️", reply_markup=main_kb())

async def send_cat(update, cat, chat_id=None):
    chat_id = chat_id or update.message.chat.id
    last_cat[chat_id] = cat
    item = random.choice(DATA[cat])
    if cat in ["قرآن","اغاني","اطربني"]:
        await update.effective_message.reply_voice(voice=item, caption="اضغط الزر لتغيير", reply_markup=change_kb())
    elif cat in ["كتب","ثريد","قصص"]:
        await update.effective_message.reply_document(document=item, caption="اضغط الزر لتغيير", reply_markup=change_kb())
    elif cat in ["هيدرات","ايدت","ميمز","افتارات بنات","افتارات عيال","افتارات تطقيم","افتارات انمي","افتارات فنانين","افتارات كيبوب","قيفات كيبوب","قيفات اطفال","قيفات رومانسيه","قيفات كوكسال","قيفات عيال","قيفات بنات"]:
        await update.effective_message.reply_photo(photo=item, caption="اضغط الزر لتغيير", reply_markup=change_kb())
    else:
        await update.effective_message.reply_text(item, reply_markup=change_kb())

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    t = update.message.text
    if t == "الختمه":
        await update.message.reply_text("الختمه\nاختر احدى الازرار", reply_markup=ReplyKeyboardMarkup([["البدء من جديد","استئناف الختمه"],["الرجوع"]], resize_keyboard=True))
    elif t == "البدء من جديد":
        user_page[update.message.chat.id] = 1
        await update.message.reply_photo(photo="https://cdn.islamic.network/quran/images/1.png", caption="صفحة 1 / 604")
    elif t == "استئناف الختمه":
        p = user_page.get(update.message.chat.id, 1)
        await update.message.reply_photo(photo=f"https://cdn.islamic.network/quran/images/{p}.png", caption=f"صفحة {p} / 604")
    elif t == "قسم القيفات":
        await update.message.reply_text("قسم القيفات\n• اختار ماتريده من القيفات .", reply_markup=qif_kb())
    elif t == "قسم الافتارات":
        await update.message.reply_text("قسم الافتارات\n• اختار مات
        
