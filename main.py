# -*- coding: utf-8 -*-
"""
🤖 بوت تيليجرام كامل - ملف واحد
✅ قائمة أزرار بنفسجية زي الصورة
✅ لوحة مطور (تشتغل على آيديك بس)
✅ نظام ترحيب للمستخدمين الجدد
✅ بحث وتحميل من API Nezuko
"""

import os
import re
import time
import logging
import requests
from dotenv import load_dotenv

from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

# ============================================================
# 1) الإعدادات
# ============================================================
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "PUT_YOUR_BOT_TOKEN_HERE").strip()
if not BOT_TOKEN or BOT_TOKEN == "PUT_YOUR_BOT_TOKEN_HERE":
    raise SystemExit(
        "❌ BOT_TOKEN غير موجود!\n"
        "➡️  حطه في ملف .env:\n    BOT_TOKEN=123456:ABC-DEF..."
    )

ADMIN_IDS = [
    int(x.strip())
    for x in os.getenv("9283160323", "").split(",")
    if x.strip().isdigit()
]

MAX_FILE_SIZE = 20 * 1024 * 1024   # 20MB حد تيليجرام
REQUEST_TIMEOUT = 30
START_TIME = time.time()

API_BASE = os.getenv("API_BASE", "https://api.nezuko-wa.web.id").rstrip("/")

ENDPOINTS = {
    "yt_search":      f"{API_BASE}/api/search/yt-search",
    "all_media":      f"{API_BASE}/api/download/all-download-media-v2",
    "spotify_search": f"{API_BASE}/api/search/spotify-search",
    "spotify_dl":     f"{API_BASE}/api/download/spotify-dl",
    "pinterest":      f"{API_BASE}/api/download/pinterest-downloader",
    "tiktok_search":  f"{API_BASE}/api/search/tiktok-search",
    "anime_search":   f"{API_BASE}/api/anime/anime-w-search",
    "anime_dl":       f"{API_BASE}/api/anime/anime-w-download",
}

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("Bot")

# ============================================================
# 2) قاعدة بيانات بسيطة في الذاكرة (تتحفظ في ملف)
# ============================================================
DATA_FILE = "bot_data.json"

import json

def load_db() -> dict:
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"users": {}, "banned": [], "broadcasts": 0, "searches": 0}


def save_db(db: dict):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(db, f, ensure_ascii=False, indent=2)
    except Exception as e:
        logger.warning("save_db failed: %s", e)


DB = load_db()


def is_admin(uid: int) -> bool:
    return uid in ADMIN_IDS


def is_banned(uid: int) -> bool:
    return str(uid) in DB["banned"]


def register_user(user):
    uid = str(user.id)
    if uid not in DB["users"]:
        DB["users"][uid] = {
            "id": user.id,
            "first_name": user.first_name or "",
            "username": user.username or "",
            "joined": time.time(),
        }
        save_db(DB)
        return True   # مستخدم جديد
    return False


# ============================================================
# 3) الأزرار (زي الصورة)
# ============================================================
EMOJIS = {
    "صوره": "🖼️",
    "غنيه": "🎵",
    "متحركه": "🎞️",
    "انمي": "🌸",
    "هيدرات": "✨",
    "اقتباسات": "💬",
    "صور شباب": "👦",
    "صور بنات": "👧",
    "الشيخ نقشبندي": "📖",
    "قران": "🕌",
    "استوري": "📱",
    "فيلم": "🎬",
    "كت توبت": "🧥",
    "مغنين": "🎤",
    "ممثلين": "🎭",
    "مشاهير": "⭐",
    "لاعبين": "⚽",
}

MENU_ROWS = [
    ("صوره", "غنيه"),
    ("متحركه", "انمي"),
    ("هيدرات", "اقتباسات"),
    ("صور شباب", "صور بنات"),
    ("الشيخ نقشبندي", "قران"),
    ("استوري", "فيلم"),
    ("كت توبت",),
    ("مغنين", "ممثلين"),
    ("مشاهير", "لاعبين"),
]

CATEGORY_TEXTS = set(EMOJIS.keys())


def build_main_keyboard(uid: int | None = None) -> ReplyKeyboardMarkup:
    keyboard = []
    for row in MENU_ROWS:
        rev = list(reversed(row))
        buttons = [
            KeyboardButton(f"{EMOJIS.get(t,   )} {t}".strip())
            for t in rev
        ]
        keyboard.append(buttons)

    # زرار لوحة المطور يظهر للأدمن بس
    if uid is not None and is_admin(uid):
        keyboard.append([KeyboardButton("🛠️ لوحة المطور")])

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        is_persistent=True,
        input_field_placeholder="اختر من القائمة...",
    )


def build_cancel_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        [[KeyboardButton("❌ إلغاء")]],
        resize_keyboard=True,
        input_field_placeholder="اكتب اللي عايزه...",
    )


def build_admin_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        [
            [KeyboardButton("📊 إحصائيات"), KeyboardButton("👥 المستخدمين")],
            [KeyboardButton("📢 إذاعة"), KeyboardButton("🚫 حظر/فك حظر")],
            [KeyboardButton("🔍 فحص API"), KeyboardButton("🧹 مسح الكاش")],
            [KeyboardButton("⬅️ رجوع للقائمة")],
        ],
        resize_keyboard=True,
        is_persistent=True,
        input_field_placeholder="اختر عملية...",
    )


# ============================================================
# 4) حالة المستخدمين
# ============================================================
user_state: dict[int, dict] = {}


def reset_state(uid: int):
    user_state.pop(uid, None)


# ============================================================
# 5) أدوات API
# ============================================================
def api_get(url: str, params: dict | None = None) -> dict | None:
    try:
        r = requests.get(
            url, params=params,
            timeout=REQUEST_TIMEOUT,
            headers={"User-Agent": "TelegramBot/1.0"},
        )
        r.raise_for_status()
        return r.json()
    except Exception as e:
        logger.warning("API GET error [%s]: %s", url, e)
        return None


def extract_items(data) -> list:
    if not data:
        return []
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in ("result", "results", "data", "items", "medias", "video", "audio"):
            v = data.get(key)
            if isinstance(v, list) and v:
                return v
            if isinstance(v, dict):
                return [v]
    return []


def pick_title(it: dict) -> str:
    for k in ("title", "name", "caption", "desc", "description", "text"):
        v = it.get(k)
        if v and isinstance(v, str):
            return v.strip()[:120]
    return "بدون عنوان"


def pick_url(it: dict) -> str | None:
    for k in ("url", "download_url", "download", "link", "audio", "video", "media"):
        v = it.get(k)
        if isinstance(v, str) and v.startswith("http"):
            return v
    for k in ("medias", "urls", "qualities", "formats", "links"):
        v = it.get(k)
        if isinstance(v, list):
            for sub in v:
                if isinstance(sub, dict):
                    u = pick_url(sub)
                    if u:
                        return u
                elif isinstance(sub, str) and sub.startswith("http"):
                    return sub
    return None


# ============================================================
# 6) استدعاءات الأقسام
# ============================================================
def search_for_category(category: str, query: str) -> tuple[list, str]:
    if category == "غنيه":
        data = api_get(ENDPOINTS["yt_search"], {"q": query})
        return extract_items(data), "audio"
    if category == "انمي":
        data = api_get(ENDPOINTS["anime_search"], {"q": query})
        return extract_items(data), "anime"
    if category == "متحركه":
        data = api_get(ENDPOINTS["tiktok_search"], {"q": query})
        return extract_items(data), "video"
    if category in ("صوره", "صور شباب", "صور بنات", "هيدرات", "اقتباسات", "استوري"):
        data = api_get(ENDPOINTS["pinterest"], {"q": query})
        return extract_items(data), "image"
    if category in ("فيلم", "مغنين", "ممثلين", "مشاهير", "لاعبين",
                    "الشيخ نقشبندي", "قران", "كت توبت"):
        data = api_get(ENDPOINTS["all_media"], {"url": query})
        if not extract_items(data):
            data = api_get(ENDPOINTS["yt_search"], {"q": query})
        return extract_items(data), "generic"
    return [], "generic"


def download_for_category(category: str, item: dict) -> str | None:
    direct = pick_url(item)
    if direct:
        return direct
    if category == "انمي":
        ident = item.get("id") or item.get("slug") or item.get("url")
        if ident:
            data = api_get(ENDPOINTS["anime_dl"], {"id": ident})
            for it in extract_items(data):
                u = pick_url(it)
                if u:
                    return u
    if category == "غنيه":
        data = api_get(ENDPOINTS["spotify_dl"], {"url": item.get("url", "")})
        for it in extract_items(data):
            u = pick_url(it)
            if u:
                return u
    return None


# ============================================================
# 7) أوامر المستخدم
# ============================================================
async def cmd_start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    uid = user.id

    if is_banned(uid):
        await update.message.reply_text("🚫 أنت محظور من استخدام البوت.")
        return

    is_new = register_user(user)
    reset_state(uid)

    # 🌟 ترحيب للمستخدم الجديد
    if is_new:
        welcome = (
            f"🎉 *أهلاً بيك يا {user.first_name or  صديقي }!*\n\n"
            f"🤖 ده بوت تحميل وبحث شامل فيه:\n"
            f"🎵 أغاني • 🎬 أفلام • 🎞️ متحركة • 🌸 أنمي\n"
            f"🖼️ صور • ✨ هيدرات • 💬 اقتباسات • 📖 قرآن\n\n"
            f"👇 *اختر قسم من الأزرار تحت وابدأ!*"
        )
    else:
        welcome = (
            f"👋 *أهلاً بيك تاني يا {user.first_name or  صديقي }!*\n\n"
            f"👇 اختر قسم من الأزرار تحت:"
        )

    await update.message.reply_text(
        welcome,
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=build_main_keyboard(uid),
    )


async def cmd_help(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    text = (
        "📌 *الأوامر المتاحة:*\n"
        "• /start - القائمة الرئيسية\n"
        "• /help - المساعدة\n"
        "• /cancel - إلغاء العملية الحالية\n"
        "• /about - عن البوت\n"
    )
    if is_admin(update.effective_user.id):
        text += "\n🛠️ *أوامر المطور:*\n• /admin - لوحة المطور\n"
    await update.message.reply_text(
        text,
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=build_main_keyboard(update.effective_user.id),
    )


async def cmd_cancel(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    reset_state(update.effective_user.id)
    await update.message.reply_text(
        "✅ تم الإلغاء.",
        reply_markup=build_main_keyboard(update.effective_user.id),
    )


async def cmd_about(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 *بوت التحميل الشامل*\n\n"
        "💡 بيستخدم API Nezuko للبحث والتحميل.\n"
        "⚡ سريع • آمن • مجاني\n\n"
        "📌 للتواصل مع المطور استخدم /help",
        parse_mode=ParseMode.MARKDOWN,
    )


# ============================================================
# 8) معالج الأقسام
# ============================================================
def clean_button_text(text: str) -> str:
    t = text.strip()
    if " " in t:
        first, rest = t.split(" ", 1)
        if any(ch in first for ch in "🖼🎵🎞🌸✨💬👦👧📖🕌📱🎬🧥🎤🎭⭐⚽🛠"):
            return rest.strip()
    return t


async def handle_category(update: Update, ctx: ContextTypes.DEFAULT_TYPE, category: str):
    uid = update.effective_user.id
    user_state[uid] = {"category": category, "results": []}

    prompts = {
        "غنيه": "🎵 اكتب اسم الأغنية 👇",
        "انمي": "🌸 اكتب اسم الأنمي 👇",
        "متحركه": "🎞️ اكتب اسم الفيديو/المقطع 👇",
        "صوره": "🖼️ اكتب وصف الصورة 👇",
        "صور شباب": "👦 اكتب وصف صورة الشباب 👇",
        "صور بنات": "👧 اكتب وصف صورة البنات 👇",
        "هيدرات": "✨ اكتب وصف الهيدر 👇",
        "اقتباسات": "💬 اكتب موضوع الاقتباس 👇",
        "استوري": "📱 اكتب وصف الاستوري 👇",
        "قران": "🕌 اكتب اسم السورة/القارئ 👇",
        "الشيخ نقشبندي": "📖 اكتب اسم المقطع 👇",
        "فيلم": "🎬 اكتب اسم الفيلم 👇",
        "كت توبت": "🧥 اكتب وصف الكت 👇",
        "مغنين": "🎤 اكتب اسم المغني 👇",
        "ممثلين": "🎭 اكتب اسم الممثل 👇",
        "مشاهير": "⭐ اكتب اسم المشهور 👇",
        "لاعبين": "⚽ اكتب اسم اللاعب 👇",
    }

    await update.message.reply_text(
        prompts.get(category, f"🔎 اكتب اللي عايزه في قسم {category} 👇"),
        reply_markup=build_cancel_keyboard(),
    )


# ============================================================
# 9) تنفيذ البحث
# ============================================================
async def handle_query(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    query = update.message.text.strip()

    state = user_state.get(uid)
    if not state:
        await update.message.reply_text(
            "👇 اختر قسم من القائمة الأول.",
            reply_markup=build_main_keyboard(uid),
        )
        return

    category = state["category"]
    msg = await update.message.reply_text("⏳ جاري البحث...")

    DB["searches"] = DB.get("searches", 0) + 1
    save_db(DB)

    try:
        items, kind = search_for_category(category, query)
    except Exception as e:
        logger.exception("search failed: %s", e)
        await msg.edit_text("❌ حصلت مشكلة في البحث، جرّب تاني.")
        return

    if not items:
        await msg.edit_text(
            f"❌ مفيش نتائج في قسم *{category}*.\nجرّب كلمة تانية.",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    state["results"] = items[:10]

    lines = [f"🔎 *نتائج {category}* (أول 5):\n"]
    inline_rows = []

    for i, it in enumerate(state["results"][:5], 1):
        title = pick_title(it)
        lines.append(f"*{i}.* {title}")
        inline_rows.append([
            InlineKeyboardButton(f"⬇️ تحميل {i}", callback_data=f"dl:{i-1}")
        ])

    inline_rows.append([
        InlineKeyboardButton("🔄 بحث جديد", callback_data="new_search"),
        InlineKeyboardButton("🏠 القائمة", callback_data="home"),
    ])

    await msg.edit_text(
        "\n".join(lines),
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=InlineKeyboardMarkup(inline_rows),
    )


# ============================================================
# 10) معالج أزرار Inline
# ============================================================
async def handle_callback(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    uid = query.from_user.id
    data = query.data

    if data == "home":
        reset_state(uid)
        await query.message.reply_text(
            "🏠 القائمة الرئيسية 👇",
            reply_markup=build_main_keyboard(uid),
        )
        return

    if data == "new_search":
        state = user_state.get(uid)
        if state:
            await query.message.reply_text(
                f"🔎 ابعت كلمة بحث جديدة لقسم *{state[ category ]}*:",
                parse_mode=ParseMode.MARKDOWN,
                reply_markup=build_cancel_keyboard(),
            )
        else:
            await query.message.reply_text(
                "👇 اختر قسم أول.",
                reply_markup=build_main_keyboard(uid),
            )
        return

    if data.startswith("dl:"):
        idx = int(data.split(":", 1)[1])
        state = user_state.get(uid)
        if not state or idx >= len(state["results"]):
            await query.message.reply_text("❌ النتيجة دي مش متاحة، ابحث تاني.")
            return

        item = state["results"][idx]
        category = state["category"]
        title = pick_title(item)

        status = await query.message.reply_text(
            f"⏳ جاري تجهيز: *{title}*",
            parse_mode=ParseMode.MARKDOWN,
        )

        try:
            direct = download_for_category(category, item)
        except Exception as e:
            logger.exception("download failed: %s", e)
            direct = None

        if not direct:
            await status.edit_text("❌ معرفتش أجيب رابط التحميل المباشر.")
            return

        await status.edit_text(
            f"✅ تم التجهيز!\n\n*{title}*\n🔗 {direct}",
            parse_mode=ParseMode.MARKDOWN,
        )

        await try_send_file(query, direct, title)


async def try_send_file(query, url: str, title: str):
    try:
        head = requests.head(url, timeout=10, allow_redirects=True)
        size = int(head.headers.get("Content-Length", "0") or 0)
        ctype = head.headers.get("Content-Type", "") or ""

        if size and size > MAX_FILE_SIZE:
            await query.message.reply_text(
                f"⚠️ حجم الملف كبير ({size // (1024*1024)}MB) — استخدم الرابط بالأعلى."
            )
            return

        await query.message.reply_text("📤 جاري إرسال الملف...")
        r = requests.get(url, timeout=90, stream=True)
        r.raise_for_status()
        content = r.content
        fname = re.sub(r"[^\w\-.]", "_", title)[:50] or "file"

        if "audio" in ctype or url.endswith(".mp3"):
            await query.message.reply_audio(content, filename=f"{fname}.mp3", title=title)
        elif "video" in ctype or url.endswith(".mp4"):
            await query.message.reply_video(content, filename=f"{fname}.mp4", caption=title)
        elif "image" in ctype:
            await query.message.reply_photo(content, caption=title)
        else:
            await query.message.reply_document(content, filename=fname, caption=title)
    except Exception as e:
        logger.warning("send file failed: %s", e)


# ============================================================
# 11) 🛠️ لوحة المطور (للأدمن فقط)
# ============================================================
admin_state: dict[int, str] = {}   # { admin_id: current_action }


async def cmd_admin(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    if not is_admin(uid):
        await update.message.reply_text("⛔ لوحة المطور للمطور فقط!")
        return

    admin_state.pop(uid, None)
    await update.message.reply_text(
        "🛠️ *لوحة المطور*\n\nاختر عملية من الأزرار:",
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=build_admin_keyboard(),
    )


async def handle_admin(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    text = (update.message.text or "").strip()
    action = admin_state.get(uid)

    # ====== إذاعة - استقبال النص ======
    if action == "broadcast":
        admin_state.pop(uid, None)
        await do_broadcast(update, ctx, text)
        return

    # ====== حظر - استقبال الآيدي ======
    if action == "ban":
        admin_state.pop(uid, None)
        await do_ban(update, ctx, text)
        return

    # ====== فك حظر - استقبال الآيدي ======
    if action == "unban":
        admin_state.pop(uid, None)
        await do_unban(update, ctx, text)
        return

    # ====== أزرار اللوحة ======
    if text == "📊 إحصائيات":
        await show_stats(update)
    elif text == "👥 المستخدمين":
        await show_users(update)
    elif text == "📢 إذاعة":
        admin_state[uid] = "broadcast"
        await update.message.reply_text(
            "📢 ابعت الرسالة اللي عايز تذيعها للمستخدمين 👇\n"
            "❌ اكتب /cancel للإلغاء",
        )
    elif text == "🚫 حظر/فك حظر":
        await update.message.reply_text(
            "🚫 *إدارة الحظر*\n\n"
            "ابعت: `ban 123456` للحظر\n"
            "ابعت: `unban 123456` لفك الحظر",
            parse_mode=ParseMode.MARKDOWN,
        )
        admin_state[uid] = "ban_menu"
    elif text == "🔍 فحص API":
        await check_api(update)
    elif text == "🧹 مسح الكاش":
        reset_state(uid)
        await update.message.reply_text("🧹 تم مسح الكاش ✅")
    elif text == "⬅️ رجوع للقائمة":
        admin_state.pop(uid, None)
        await update.message.reply_text(
            "🏠 رجعت للقائمة الرئيسية",
            reply_markup=build_main_keyboard(uid),
        )
    elif text.startswith("ban "):
        await do_ban(update, ctx, text.split(" ", 1)[1])
    elif text.startswith("unban "):
        await do_unban(update, ctx, text.split(" ", 1)[1])
    else:
        await update.message.reply_text(
            "🤔 مش فاهم الأمر، اختر من الأزرار 👇",
            reply_markup=build_admin_keyboard(),
        )


async def show_stats(update: Update):
    uptime = int(time.time() - START_TIME)
    h, rem = divmod(uptime, 3600)
    m, s = divmod(rem, 60)

    text = (
        "📊 *إحصائيات البوت*\n\n"
        f"👥 *المستخدمين:* {len(DB[ users ])}\n"
        f"🚫 *المحظورين:* {len(DB[ banned ])}\n"
        f"🔍 *إجمالي البحث:* {DB.get( searches , 0)}\n"
        f"📢 *الإذاعات:* {DB.get( broadcasts , 0)}\n"
        f"⏱️ *مدة التشغيل:* {h}س {m}د {s}ث\n"
    )
    await update.message.reply_text(
        text, parse_mode=ParseMode.MARKDOWN,
        reply_markup=build_admin_keyboard(),
    )


async def show_users(update: Update):
    if not DB["users"]:
        await update.message.reply_text("لا يوجد مستخدمين بعد.")
        return

    lines = ["👥 *آخر 20 مستخدم:*\n"]
    users = list(DB["users"].values())[-20:]
    for u in users:
        name = u.get("first_name") or "بدون اسم"
        un = f"@{u[ username ]}" if u.get("username") else ""
        ban = " 🚫" if str(u["id"]) in DB["banned"] else ""
        lines.append(f"• `{u[ id ]}` - {name} {un}{ban}")

    await update.message.reply_text(
        "\n".join(lines), parse_mode=ParseMode.MARKDOWN,
        reply_markup=build_admin_keyboard(),
    )


async def do_broadcast(update: Update, ctx: ContextTypes.DEFAULT_TYPE, msg_text: str):
    if not msg_text:
        await update.message.reply_text("❌ الرسالة فاضية!")
        return

    sent = 0
    failed = 0
    users = list(DB["users"].keys())

    status = await update.message.reply_text(f"📢 جاري الإرسال لـ {len(users)} مستخدم...")

    for uid_str in users:
        try:
            await ctx.bot.send_message(int(uid_str), msg_text)
            sent += 1
            await ctx.bot.send_chat_action(int(uid_str), "typing")  # تهوية بسيطة
        except Exception:
            failed += 1

    DB["broadcasts"] = DB.get("broadcasts", 0) + 1
    save_db(DB)

    await status.edit_text(
        f"✅ *تم الإذاعة!*\n\n"
        f"📤 نجح: {sent}\n"
        f"❌ فشل: {failed}",
        parse_mode=ParseMode.MARKDOWN,
    )


async def do_ban(update: Update, ctx: ContextTypes.DEFAULT_TYPE, target_str: str):
    target_str = target_str.strip()
    if not target_str.isdigit():
        await update.message.reply_text("❌ اكتب آيدي صحيح (أرقام فقط).")
        return

    if target_str in DB["banned"]:
        await update.message.reply_text("⚠️ ده محظور أصلاً.")
        return

    DB["banned"].append(target_str)
    save_db(DB)

    await update.message.reply_text(
        f"🚫 تم حظر `{target_str}`",
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=build_admin_keyboard(),
    )


async def do_unban(update: Update, ctx: ContextTypes.DEFAULT_TYPE, target_str: str):
    target_str = target_str.strip()
    if target_str not in DB["banned"]:
        await update.message.reply_text("⚠️ ده مش محظور.")
        return

    DB["banned"].remove(target_str)
    save_db(DB)

    await update.message.reply_text(
        f"✅ تم فك حظر `{target_str}`",
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=build_admin_keyboard(),
    )


async def check_api(update: Update):
    results = []
    for name, url in ENDPOINTS.items():
        t0 = time.time()
        try:
            r = requests.head(url, timeout=10)
            ms = int((time.time() - t0) * 1000)
            emoji = "✅" if r.status_code < 500 else "⚠️"
            results.append(f"{emoji} `{name}` - {r.status_code} ({ms}ms)")
        except Exception as e:
            results.append(f"❌ `{name}` - error: {str(e)[:40]}")

    await update.message.reply_text(
        "🔍 *فحص API:*\n\n" + "\n".join(results),
        parse_mode=ParseMode.MARKDOWN,
        reply_markup=build_admin_keyboard(),
    )


# ============================================================
# 12) الراوتر الرئيسي
# ============================================================
ADMIN_BUTTONS = {
    "📊 إحصائيات", "👥 المستخدمين", "📢 إذاعة",
    "🚫 حظر/فك حظر", "🔍 فحص API", "🧹 مسح الكاش",
    "⬅️ رجوع للقائمة",
}


async def router(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").strip()
    user = update.effective_user
    uid = user.id

    # حظر
    if is_banned(uid):
        await update.message.reply_text("🚫 أنت محظور من استخدام البوت.")
        return

    # تسجيل المستخدم لو جديد
    register_user(user)

    # زر الإلغاء
    if "إلغاء" in text:
        reset_state(uid)
        admin_state.pop(uid, None)
        await update.message.reply_text(
            "✅ تم الإلغاء.",
            reply_markup=build_main_keyboard(uid),
        )
        return

    # ════════ لوحة المطور ════════
    if text == "🛠️ لوحة المطور" or text == "/admin":
        if is_admin(uid):
            await cmd_admin(update, ctx)
        else:
            await update.message.reply_text("⛔ للمطور فقط!")
        return

    # لو في عملية مطور جارية
    if uid in admin_state and is_admin(uid):
        action = admin_state[uid]
        # لو في استقبال بيانات (broadcast / ban / unban)
        if action in ("broadcast", "ban", "unban"):
            await handle_admin(update, ctx)
            return

    # أزرار لوحة المطور
    if is_admin(uid) and (text in ADMIN_BUTTONS or text.startswith(("ban ", "unban "))):
        await handle_admin(update, ctx)
        return

    # ════════ الأقسام العادية ════════
    cleaned = clean_button_text(text)
    if cleaned in CATEGORY_TEXTS:
        await handle_category(update, ctx, cleaned)
        return

    # غير كده = بحث
    await handle_query(update, ctx)


# ============================================================
# 13) التشغيل
# ============================================================
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("cancel", cmd_cancel))
    app.add_handler(CommandHandler("about", cmd_about))
    app.add_handler(CommandHandler("admin", cmd_admin))

    app.add_handler(CallbackQueryHandler(handle_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, router))

    logger.info("✅ البوت شغال... اضغط Ctrl+C للإيقاف")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
    
