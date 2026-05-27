import requests
import json
import time
import os
import random
import math
import base64
import hashlib
import re
from datetime import datetime, timedelta, date

# ==================== تنظیمات اصلی ====================
TOKEN = "56569813:Mctkc68tTKP5Su4bSJUymXgbFxwt1IoQwCA"
BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}/"
ADMIN_ID = 958054722
DATA_FILE = "Matrix_data.json"
BACKUP_DIR = "backups"
LOG_FILE = "error.log"
ACTIVITY_LOG = "activity.log"
BOT_LINK = "@ApexWorldBot"
ADMIN_PASSWORD = "ApexMatrix@2024"

# ==================== قیمت‌ها و نرخ‌ها ====================
TRANSFER_FEE = 0.05
BATTLE_COOLDOWN = 120
TRANSFER_COOLDOWN = 120
HARVEST_COOLDOWN = 3600
NEWS_PER_PAGE = 5
ALLIANCES_PER_PAGE = 5
PLAYERS_PER_PAGE = 5
MAX_ATTACKS_PER_DAY = 10
MAX_TRANSFERS_PER_DAY = 3
MAX_TRANSFER_AMOUNT = 5000
NEWBIE_PROTECTION_HOURS = 24
CHAIN_ATTACK_LIMIT = 3
MIN_POWER_RATIO = 0.2
DEFENSE_PROTECTION_HOURS = 12
MAX_DEFENSES_BEFORE_PROTECTION = 3
MAINTENANCE_INTERVAL = 7
MAINTENANCE_COST_RATIO = 0.15
MAINTENANCE_PENALTY = 0.5
LOAN_INTEREST_RATE = 0.2
LOAN_DURATION_DAYS = 7
INSURANCE_COST = 1000
INSURANCE_COVERAGE = 0.5
INSURANCE_DURATION = 24
MAX_REQ_PER_MIN = 15

FOOD_PER_CITIZEN = 3
FOOD_TRAIN_COST = {
    "vikings": 20, "knights": 40, "archers": 30,
    "catapult": 100, "war_elephant": 150, "alchemist": 60
}

# ==================== کانال‌ها و بیانیه ====================
CHANNELS = ["@alireza_apex", "@apex_statements"]
CHANNELS_LINK = ["https://ble.ir/alireza_apex", "https://ble.ir/apex_statements"]
STATEMENTS_CHANNEL = "@apex_statements"

# ==================== درجات نظامی ====================
COMMANDER_RANKS = {
    1: {"name": "سرباز وظیفه", "emoji": "🎖️", "xp_required": 0, "bonus": 0, "desc": "تازه وارد میدان نبرد"},
    2: {"name": "سرباز یکم", "emoji": "🎖️", "xp_required": 100, "bonus": 5, "desc": "+۵٪ تخفیف آموزش"},
    3: {"name": "سرجوخه", "emoji": "🎖️⭐", "xp_required": 300, "bonus": 10, "desc": "سقف حمله روزانه +۱"},
    4: {"name": "گروهبان دوم", "emoji": "🎖️⭐⭐", "xp_required": 800, "bonus": 15, "desc": "قفل تجهیزات «جلیقه» باز شد"},
    5: {"name": "گروهبان یکم", "emoji": "🎖️⭐⭐⭐", "xp_required": 1500, "bonus": 20, "desc": "+۱۰٪ تخفیف آموزش"},
    6: {"name": "استوار دوم", "emoji": "🎖️🌟", "xp_required": 2500, "bonus": 25, "desc": "سقف حمله روزانه +۲"},
    7: {"name": "استوار یکم", "emoji": "🎖️🌟🌟", "xp_required": 4000, "bonus": 30, "desc": "قفل تجهیزات «بیسیم» باز شد"},
    8: {"name": "ستوان دوم", "emoji": "👨‍✈️", "xp_required": 6000, "bonus": 35, "desc": "+۵٪ درآمد از ساختمان‌ها"},
    9: {"name": "ستوان یکم", "emoji": "👨‍✈️⭐", "xp_required": 9000, "bonus": 40, "desc": "سقف حمله روزانه +۳"},
    10: {"name": "سروان", "emoji": "👨‍✈️⭐⭐", "xp_required": 13000, "bonus": 45, "desc": "قفل تجهیزات «تانک» باز شد"},
    11: {"name": "سرگرد", "emoji": "👨‍✈️🌟🌟", "xp_required": 18000, "bonus": 50, "desc": "+۱۵٪ تخفیف آموزش"},
    12: {"name": "سرهنگ دوم", "emoji": "🧑‍💼", "xp_required": 25000, "bonus": 55, "desc": "سقف حمله روزانه +۴"},
    13: {"name": "سرهنگ", "emoji": "🧑‍💼⭐", "xp_required": 35000, "bonus": 60, "desc": "قفل تجهیزات «لانچر موشک» باز شد"},
    14: {"name": "سرتیپ", "emoji": "🧑‍💼🌟🌟", "xp_required": 50000, "bonus": 65, "desc": "+۱۰٪ درآمد از ساختمان‌ها"},
    15: {"name": "سرلشکر", "emoji": "🧑‍💼🌟🌟🌟", "xp_required": 75000, "bonus": 70, "desc": "سقف حمله روزانه +۵"},
    16: {"name": "سپهبد", "emoji": "👑", "xp_required": 100000, "bonus": 75, "desc": "قفل تجهیزات «میدان مین» باز شد"},
    17: {"name": "ارتشبد", "emoji": "👑⭐", "xp_required": 150000, "bonus": 80, "desc": "+۲۰٪ تخفیف آموزش"},
    18: {"name": "مارشال بزرگ", "emoji": "👑🌟🌟", "xp_required": 200000, "bonus": 100, "desc": "سقف حمله روزانه +۱۰ + عنوان ویژه"}
}

# ==================== راهنمای گروهبان Apex ====================
APEX_GUIDE = {
    1: "🪖 *گروهبان Apex:* \"سرباز! به دنیای جنگ خوش اومدی.\n\n📌 *ماموریت اول:* ۳ تا پناهگاه بساز (جمعیتت بره بالا)\n📌 *ماموریت دوم:* ۵ تا سرباز آموزش بده\n📌 *ماموریت سوم:* ۱ تا جیره‌گاه بساز\n\n💡 پایه رو محکم کن، من کمکت می‌کنم فرمانده بزرگی بشی!\"",
    2: "🎖️ *گروهبان Apex:* \"آفرین سرباز یکم!\n\n✨ *راهنمای طلا:*\n• کارخانه اسلحه بساز (۱۵ طلا/ساعت)\n• طلا مثل سوخت پایگاهه، بدون طلا نمی‌تونی ارتقا بدی\n• از طلا برای آموزش نیرو و خرید تجهیزات استفاده کن\n\n💰 پاداش درجه: +۵٪ تخفیف آموزش\"",
    3: "🎖️⭐ *گروهبان Apex:* \"سرجوخه! قدرتت داره بیشتر میشه.\n\n🏛️ *ساختمان‌های جدید:*\n• مخزن سوخت (۵۰ طلا/ساعت) ← درآمد اصلی طلا\n• پادگان نظامی (۳۰+ سقف نیرو) ← ارتش بزرگتر\n\n⚔️ پاداش درجه: سقف حمله روزانه +۱ (الان می‌تونی ۱۱ بار حمله کنی)\"",
    4: "🎖️⭐⭐ *گروهبان Apex:* \"گروهبان دوم! وقت تجهیزات رسیده.\n\n🛡️ *تجهیزات جدید:*\n• جلیقه ضدگلوله (-۱۰٪ آسیب)\n• قفل این تجهیزات با درجه ۴ باز شد\n\n🏥 *ساختمان جدید:* بیمارستان صحرایی (-۲۰٪ تلفات)\n\n🎯 *نیروی جدید:* کماندو (قدرت ۱۰) - برای حملات سریع\"",
    5: "🎖️⭐⭐⭐ *گروهبان Apex:* \"گروهبان یکم! اقتصادت رو قوی کن.\n\n🏭 *ساختمان‌های جدید:*\n• پالایشگاه (+۱۰۰ غذا/ساعت)\n• باشگاه افسران (+۱۰٪ درآمد کلی)\n\n💰 پاداش درجه: +۱۰٪ تخفیف آموزش\"",
    6: "🌟 *گروهبان Apex:* \"استوار دوم! به نیمه راه رسیدی.\n\n📦 *ساختمان جدید:* انبار تسلیحات (+۲۰ طلا/ساعت)\n🎯 *نیروی جدید:* تک‌تیرانداز (قدرت ۷، برد بلند)\n\n⚔️ پاداش درجه: سقف حمله روزانه +۲ (الان ۱۲ بار)\"",
    7: "🌟🌟 *گروهبان Apex:* \"استوار یکم! بندر رو باز کردی.\n\n🚢 *ساختمان جدید:* بندر (+۳۰ طلا، +۳۰ غذا/ساعت)\n📻 *تجهیزات جدید:* بیسیم (+۲۰٪ قدرت کل ارتش)\n\n💡 این ساختمون هم طلا میده هم غذا - حیفه که نسازی!\"",
    8: "👨‍✈️ *گروهبان Apex:* \"ستوان دوم! قوی‌ترین نیروی زمینی در دسترسه.\n\n🛡️ *نیروی جدید:* تانک (قدرت ۵۰)\n🔫 *نکته:* تانک رو با تجهیزات ترکیب کن تا قدرتت چند برابر بشه\n\n📈 پاداش درجه: +۵٪ درآمد از ساختمان‌ها\"",
    9: "👨‍✈️⭐ *گروهبان Apex:* \"ستوان یکم! تبریک میگم.\n\n✨ *دستاورد:* همه ساختمان‌ها برات بازه\n🎯 *هدف بعدی:* رسیدن به درجه ۱۰ برای تجهیزات تهاجمی\n\n⚔️ پاداش درجه: سقف حمله روزانه +۳ (الان ۱۳ بار)\"",
    10: "👨‍✈️⭐⭐ *گروهبان Apex:* \"سروان! وقت تجهیزات حرفه‌ای‌ست.\n\n🔫 *تجهیزات تهاجمی جدید:*\n• مسلسل (+۵۰٪ قدرت سرباز)\n• موشک‌انداز (+۵۰٪ قدرت کماندو)\n• دراگونوف (+۵۰٪ قدرت تک‌تیرانداز)\n\n💡 با این تجهیزات، قدرتت چند برابر میشه!\"",
    11: "👨‍✈️🌟🌟 *گروهبان Apex:* \"سرگرد! پزشک رزمی رو فراموش نکن.\n\n💉 *نیروی جدید:* پزشک رزمی (قدرت ۲۵)\n🩺 *نکته:* پزشک‌ها توی نبرد به نیروهات کمک می‌کنن و تلفات رو کاهش میدن\n\n💰 پاداش درجه: +۱۵٪ تخفیف آموزش\"",
    12: "🧑‍💼 *گروهبان Apex:* \"سرهنگ دوم! وقت اتحاد ساختن‌ست.\n\n🏰 *اتحاد:*\n• با بقیه متحد شو\n• قدرتت رو چند برابر کن\n• ۶ نقش مختلف برای مدیریت\n\n🤝 *نکته:* توی اتحاد، حملات گروهی می‌تونی ترتیب بدی\"",
    13: "🧑‍💼⭐ *گروهبان Apex:* \"سرهنگ! قدرت آتشِ سنگین.\n\n🏗️ *تجهیزات جدید:* لانچر موشک (+۸۰٪ قدرت توپخانه)\n💣 *نکته:* با این تجهیزات، توپخانه‌هات تبدیل به موشک‌انداز میشن\n\n⚔️ پاداش درجه: سقف حمله روزانه +۴ (الان ۱۴ بار)\"",
    14: "🧑‍💼🌟🌟 *گروهبان Apex:* \"سرتیپ! بیسیم رو ساختی؟\n\n📡 *تجهیزات جدید:* بیسیم (۲۰٪ قدرت کل ارتش)\n🎯 *نکته:* بیسیم هماهنگی نیروهات رو بالا میبره\n\n📈 پاداش درجه: +۱۰٪ درآمد از ساختمان‌ها\"",
    15: "🧑‍💼🌟🌟🌟 *گروهبان Apex:* \"سرلشکر! تقریباً به اوج رسیدی.\n\n🛡️ *تجهیزات دفاعی کامل:*\n• جلیقه ضدگلوله (-۱۰٪ آسیب)\n• لباس استتار (-۱۵٪ آسیب)\n• سیم خاردار (+۲۰٪ دفاع)\n• برج دیده‌بانی (+۳۰٪ دفاع)\n• میدان مین (-۳۰٪ قدرت مهاجم)\n\n⚔️ پاداش درجه: سقف حمله روزانه +۵ (الان ۱۵ بار)\"",
    16: "👑 *گروهبان Apex:* \"سپهبد! درود بر فرمانده.\n\n🏥 *ارتقای ویژه:* بیمارستان صحرایی (-۲۰٪ تلفات)\n🍻 *ارتقای ویژه:* باشگاه افسران (+۱۰٪ درآمد)\n\n💡 این دو ساختمان الان اثر بیشتری دارن!\"",
    17: "👑⭐ *گروهبان Apex:* \"ارتشبد! یک قدم مونده به افتخار نهایی.\n\n📦 *آخرین توصیه:* انبار تسلیحات رو حداکثر کن\n💰 پاداش درجه: +۲۰٪ تخفیف آموزش\"",
    18: "👑🌟🌟 *گروهبان Apex:* \"مارشال بزرگ!\n\n🏆 *تو افسانه‌ای.*\n📜 *توصیه نهایی:* عادلانه حکومت کن، به ضعیف‌ها رحم کن، از قدرتت برای ساختن استفاده کن.\n\n🌟 تو به همه چی رسیدی. حالا نوبت توئه که به دیگران کمک کنی قهرمان بشن.\n\n⚔️ پاداش ویژه: سقف حمله روزانه +۱۰ (الان ۲۰ بار)\""
}

# ==================== قیمت‌ها ====================
PRICES = {
    "vikings": 10, "knights": 20, "archers": 15, "catapult": 50,
    "war_elephant": 80, "alchemist": 40, "sword": 30, "lance": 50,
    "longbow": 40, "siege_tower": 100, "war_drum": 120, "shield": 25,
    "armor": 45, "wall": 70, "tower": 120, "moat": 90, "house": 30,
    "farm": 25, "workshop": 50, "hospital": 100, "tavern": 80, "market": 120,
    "barracks": 200, "gold_mine": 500, "oil_rig": 400, "trade_post": 300,
    "create_alliance": 2000, "change_name": 500, "change_alliance_name": 1000
}

# ==================== قدرت واحدها ====================
UNIT_POWER = {
    "vikings": 5, "knights": 10, "archers": 7,
    "catapult": 20, "war_elephant": 50, "alchemist": 25
}

# ==================== درآمد ساختمان‌ها ====================
BUILDING_INCOME = {
    "gold_mine": {"gold": 50, "food": 0}, "oil_rig": {"gold": 0, "food": 100},
    "trade_post": {"gold": 30, "food": 30}, "market": {"gold": 20, "food": 0},
    "farm": {"gold": 0, "food": 10}, "workshop": {"gold": 15, "food": 0}
}

# ==================== پکیج‌ها ====================
PACKAGES = {
    "starter": {"name": "🌟 پکیج شروع", "price_toman": 2500,
        "items": {"gold": 10000, "vikings": 20, "knights": 10, "archers": 15, "sword": 2, "shield": 2}},
    "offensive": {"name": "⚔️ پکیج تهاجمی", "price_toman": 5000,
        "items": {"gold": 30000, "catapult": 5, "war_elephant": 2, "alchemist": 8, "siege_tower": 3, "war_drum": 2}},
    "defensive": {"name": "🛡️ پکیج دفاعی", "price_toman": 5000,
        "items": {"gold": 30000, "wall": 3, "tower": 2, "moat": 2, "armor": 5, "shield": 5}},
    "gold": {"name": "💰 پکیج طلا", "price_toman": 5000, "items": {"gold": 50000}},
    "ultimate": {"name": "👑 پکیج نهایی", "price_toman": 15000,
        "items": {"gold": 150000, "vikings": 50, "knights": 30, "archers": 40, "catapult": 10,
                  "war_elephant": 5, "alchemist": 15, "sword": 10, "shield": 10, "armor": 8,
                  "war_drum": 5, "gold_mine": 2, "oil_rig": 2}},
    "spy": {"name": "🕵️ پکیج جاسوس", "price_toman": 1000, "items": {"spy_quota": 5}},
    "reputation": {"name": "⭐ پکیج اعتبار", "price_toman": 1000, "items": {"reputation": 50}}
}

# ==================== نام فارسی آیتم‌ها ====================
ITEM_NAMES_FA = {
    "gold": "طلا", "vikings": "سرباز", "knights": "کماندو", "archers": "تک‌تیرانداز",
    "catapult": "توپخانه", "war_elephant": "تانک", "alchemist": "پزشک رزمی",
    "sword": "مسلسل", "lance": "موشک‌انداز", "longbow": "دراگونوف",
    "siege_tower": "لانچر موشک", "war_drum": "بیسیم",
    "shield": "جلیقه ضدگلوله", "armor": "لباس استتار",
    "wall": "سیم خاردار", "tower": "برج دیده‌بانی", "moat": "میدان مین",
    "house": "پناهگاه", "farm": "جیره‌گاه", "workshop": "کارخانه اسلحه",
    "hospital": "بیمارستان صحرایی", "tavern": "باشگاه افسران", "market": "انبار تسلیحات",
    "barracks": "پادگان نظامی", "gold_mine": "مخزن سوخت", "oil_rig": "پالایشگاه",
    "trade_post": "بندر", "spy_quota": "سهمیه جاسوسی", "reputation": "اعتبار"
}

# ==================== جوایز گردونه شانس ====================
WHEEL_PRIZES = [
    {"text": "🎉 ۲۰۰۰ طلا جایزه گرفتی!", "effect": lambda p: p.update({"gold": p["gold"] + 2000})},
    {"text": "🌾 ۱۵۰۰ غذا به انبارت اضافه شد!", "effect": lambda p: p.update({"food": p["food"] + 1500})},
    {"text": "🎖️ ۳ سرباز به ارتشت پیوستن!", "effect": lambda p: p.update({"vikings": p.get("vikings",0) + 3})},
    {"text": "🔫 ۲ کماندو رایگان!", "effect": lambda p: p.update({"knights": p.get("knights",0) + 2})},
    {"text": "🔫 ۱ مسلسل جدید!", "effect": lambda p: p.update({"sword": p.get("sword",0) + 1})},
    {"text": "🦺 ۱ جلیقه ضدگلوله!", "effect": lambda p: p.update({"shield": p.get("shield",0) + 1})},
    {"text": "⛽ یه مخزن سوخت!", "effect": lambda p: p.update({"gold_mine": p.get("gold_mine",0) + 1})},
    {"text": "🛢️ یه پالایشگاه!", "effect": lambda p: p.update({"oil_rig": p.get("oil_rig",0) + 1})},
]

# ==================== رویدادهای تصادفی ====================
STORY_EVENTS = [
    {"title": "🌪️ طوفان سهمگین", "msg": "طوفانی ناگهانی محصولات جیره‌گاهت رو نابود کرد!", "effects": {"food": -200, "happiness": -10}},
    {"title": "🎭 شورش سربازان", "msg": "سربازان از حقوق کم خشمگین شدن!", "effects": {"gold": -500, "population": -20, "happiness": -15}},
    {"title": "🕊️ کاروان کمک", "msg": "کاروان‌های بین‌المللی به پایگاهت کمک کردن.", "effects": {"gold": 300, "food": 200, "happiness": 5}},
    {"title": "⚔️ داوطلبان جدید", "msg": "جوانان داوطلب برای دفاع از پایگاهت ثبت‌نام کردن.", "effects": {"vikings": 5, "happiness": 10}},
    {"title": "🔥 حمله پهپادی", "msg": "پهپادهای دشمن به انبارهای سوختت حمله کردن!", "effects": {"gold": -1000, "food": -500, "happiness": -20}},
    {"title": "✨ کشف نفت", "msg": "کارگران در حال حفاری، یه منبع نفت پیدا کردن!", "effects": {"gold": 800, "happiness": 15}},
    {"title": "🛡️ ورود مزدوران", "msg": "مزدورانی حرفه‌ای برای حفاظت از پایگاهت اعلام آمادگی کردن.", "effects": {"knights": 3, "sword": 1, "happiness": 5}},
    {"title": "🍂 تحریم اقتصادی", "msg": "تحریم‌های بین‌المللی باعث کاهش درآمدت شد.", "effects": {"food": -400, "happiness": -10}},
    {"title": "🎉 رژه نظامی", "msg": "رژه نظامی باعث افزایش روحیه نیروها شد.", "effects": {"happiness": 20, "population": 30}},
    {"title": "📜 فرمانده خردمند", "msg": "با تدبیر تو، اقتصاد پایگاه رونق گرفت.", "effects": {"gold": 500, "food": 300, "happiness": 10}},
]

# ==================== دستاوردها ====================
ACHIEVEMENTS = {
    "first_blood": {"name": "اولین خون", "emoji": "🎯", "desc": "اولین حمله موفق", "reward": 10},
    "warrior_10": {"name": "سرباز حرفه‌ای", "emoji": "⚔️", "desc": "۱۰ حمله موفق", "reward": 25},
    "warrior_50": {"name": "کهنه‌سرباز", "emoji": "⚔️", "desc": "۵۰ حمله موفق", "reward": 50},
    "warrior_100": {"name": "فرمانده نبرد", "emoji": "🏆", "desc": "۱۰۰ حمله موفق", "reward": 100},
    "defender_10": {"name": "مدافع پایگاه", "emoji": "🛡️", "desc": "۱۰ دفاع موفق", "reward": 25},
    "millionaire": {"name": "میلیونر", "emoji": "💰", "desc": "جمع‌آوری ۱,۰۰۰,۰۰۰ طلا", "reward": 100},
    "builder_20": {"name": "مهندس", "emoji": "🏗️", "desc": "ساخت ۲۰ ساختمان", "reward": 30},
    "trainer_50": {"name": "مربی", "emoji": "🎖️", "desc": "آموزش ۵۰ نیرو", "reward": 30},
    "rank_10": {"name": "فرمانده", "emoji": "👨‍✈️", "desc": "رسیدن به درجه سروان", "reward": 60},
    "rank_18": {"name": "افسانه", "emoji": "👑", "desc": "رسیدن به مارشال بزرگ", "reward": 200},
    "sword_master": {"name": "شمشیرزن", "emoji": "🗡️", "desc": "۵۰ حمله موفق با سرباز", "reward": 20},
    "sniper": {"name": "تک‌تیرانداز حرفه‌ای", "emoji": "🏹", "desc": "۳۰ حمله موفق با تک‌تیرانداز", "reward": 25},
    "artillery": {"name": "توپچی ماهر", "emoji": "💣", "desc": "۲۰ حمله موفق با توپخانه", "reward": 30},
    "invincible": {"name": "غیرقابل نفوذ", "emoji": "🛡️", "desc": "۵۰ دفاع موفق", "reward": 50},
    "merchant": {"name": "تاجر", "emoji": "💰", "desc": "۱۰۰ انتقال موفق", "reward": 40},
    "master_builder": {"name": "سازنده حرفه‌ای", "emoji": "🏛️", "desc": "۱۰۰ ساختمان ساخته شده", "reward": 50},
    "commander": {"name": "فرمانده کل", "emoji": "🎖️", "desc": "رسیدن به درجه ۱۵", "reward": 100},
    "conqueror": {"name": "فاتح", "emoji": "👑", "desc": "نابودی ۱۰۰۰۰ نیروی دشمن", "reward": 150},
    "diplomat": {"name": "دیپلمات", "emoji": "🤝", "desc": "عضویت ۱۰۰ نفر در اتحاد تو", "reward": 80},
    "veteran": {"name": "قدیمی", "emoji": "⏰", "desc": "۱۰۰ روز حضور در بازی", "reward": 60}
}

# ==================== نقش‌های اتحاد ====================
ALLIANCE_ROLES = {
    "leader": {"can_manage_roles": True, "can_kick": True, "can_treasury": True, "can_invite": True, "can_war": True},
    "co_leader": {"can_manage_roles": False, "can_kick": True, "can_treasury": True, "can_invite": True, "can_war": True},
    "general": {"can_manage_roles": False, "can_kick": False, "can_treasury": False, "can_invite": True, "can_war": True},
    "treasurer": {"can_manage_roles": False, "can_kick": False, "can_treasury": True, "can_invite": False, "can_war": False},
    "spy": {"can_manage_roles": False, "can_kick": False, "can_treasury": False, "can_invite": False, "can_war": False},
    "member": {"can_manage_roles": False, "can_kick": False, "can_treasury": False, "can_invite": False, "can_war": False}
}

# ==================== وضعیت اولیه بازی ====================
game_state = {
    "players": {}, "alliances": {}, "wars": [], "active_wars": {}, "battles": [], "news": [],
    "statements": [], "waiting_for": {}, "bot_start_time": time.time(), "online_users": set(),
    "banned_kingdoms": [], "card_requests": [], "referrals": {}, "last_tax_collection": {},
    "transfers": [], "spy_requests": [], "admin_username": None, "admin_bale_username": "wzxqrmt",
    "last_income_time": time.time(), "daily_missions": {},
    "last_gold_snapshot": {}, "last_gold_snapshot_time": time.time(),
    "player_rank_xp": {}, "player_rank_level": {},
    "last_food_consumption": {}, "daily_attacks": {}, "daily_transfers": {},
    "war_enabled": True, "attack_history": {}, "registration_history": {},
    "player_achievements": {}, "daily_login_streak": {}, "last_login_date": {},
    "last_attack_reset_date": "", "admin_reports": {}, "defense_history": {}, "defense_protection": {},
    "last_maintenance": {}, "loan_requests": [], "active_loans": {}, "insurance": {},
    "promo_codes": {}, "daily_sale": {}, "daily_sale_used": {}, "last_sale_reset": "",
    "battle_reports": {}, "admin_session": {}, "reports": [], "alliance_logs": {},
    "user_ips": {}, "phonebook_cache": {}, "phonebook_cache_time": 0,
    "battle_chance_cache": {}
}

# ==================== متغیرهای سراسری ====================
rate_limit = {}
ENCRYPTION_KEY = "MatrisKey2024!@#"
power_cache = {}
promo_code_creation = {}

# ==================== توابع کمکی ====================
def _derive_key_bytes(password):
    h = hashlib.sha256(password.encode('utf-8')).digest()
    return h * 2

def encrypt_data(data_str):
    key = _derive_key_bytes(ENCRYPTION_KEY)
    data_bytes = data_str.encode('utf-8')
    encrypted = bytes([data_bytes[i] ^ key[i % len(key)] for i in range(len(data_bytes))])
    return base64.b64encode(encrypted).decode('utf-8')

def decrypt_data(enc_str):
    key = _derive_key_bytes(ENCRYPTION_KEY)
    encrypted = base64.b64decode(enc_str)
    decrypted = bytes([encrypted[i] ^ key[i % len(key)] for i in range(len(encrypted))])
    return decrypted.decode('utf-8')

def strip_html(text):
    clean = re.compile('<.*?>')
    return re.sub(clean, '', text)

def contains_url(text):
    url_pattern = re.compile(r'https?://\S+|www\.\S+|ble\.ir/\S+')
    return bool(url_pattern.search(text))

def sanitize_name(name, user_id=None):
    name = strip_html(name)
    if contains_url(name):
        if user_id and str(user_id) in game_state["players"]:
            game_state["players"][str(user_id)]["reputation"] = game_state["players"][str(user_id)].get("reputation", 0) - 5
            save_data()
        raise ValueError("استفاده از لینک مجاز نیست")
    if len(name) < 3:
        raise ValueError("حداقل ۳ حرف")
    return name

def check_rate(user_id):
    if user_id == ADMIN_ID:
        return True
    now = time.time()
    if user_id not in rate_limit:
        rate_limit[user_id] = []
    rate_limit[user_id] = [t for t in rate_limit[user_id] if now - t < 60]
    if len(rate_limit[user_id]) >= MAX_REQ_PER_MIN:
        return False
    rate_limit[user_id].append(now)
    return True

def get_cached_power(user_id):
    now = time.time()
    uid = str(user_id)
    if uid in power_cache:
        ts, off, defe, gold, food = power_cache[uid]
        if now - ts < 60:
            return off, defe, gold, food
    return None

def set_cached_power(user_id, off, defe, gold, food):
    power_cache[str(user_id)] = (time.time(), off, defe, gold, food)

def clear_power_cache(user_id=None):
    if user_id:
        power_cache.pop(str(user_id), None)
    else:
        power_cache.clear()

def log_error(err):
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] {err}\n")
    except:
        pass

def log_activity(activity):
    try:
        with open(ACTIVITY_LOG, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] {activity}\n")
    except:
        pass

def backup_data():
    try:
        if not os.path.exists(BACKUP_DIR):
            os.makedirs(BACKUP_DIR)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = os.path.join(BACKUP_DIR, f"Matrix_data_backup_{timestamp}.json")
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as src, open(backup_file, 'w', encoding='utf-8') as dst:
                dst.write(src.read())
    except Exception as e:
        log_error(f"پشتیبان‌گیری ناموفق: {e}")

def save_data():
    try:
        data = game_state.copy()
        data["online_users"] = list(game_state["online_users"])
        plain = json.dumps(data, ensure_ascii=False)
        encrypted = encrypt_data(plain)
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            f.write(encrypted)
    except Exception as e:
        log_error(f"خطا در ذخیره: {e}")

def load_data():
    global game_state
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                encrypted = f.read()
            if encrypted:
                try:
                    plain = decrypt_data(encrypted)
                    loaded = json.loads(plain)
                except:
                    loaded = json.loads(encrypted)
                    print("⚠️ نسخه قدیمی فایل دیتا شناسایی شد.")
                if "online_users" in loaded:
                    loaded["online_users"] = set(loaded["online_users"])
                for key in ["statements","waiting_for","last_tax_collection","transfers","alliances","battles","news","card_requests","banned_kingdoms","spy_requests","active_wars","daily_missions","last_gold_snapshot","player_rank_xp","last_food_consumption","daily_attacks","daily_transfers","attack_history","registration_history","player_achievements","daily_login_streak","last_login_date","last_attack_reset_date","admin_reports","defense_history","defense_protection","last_maintenance","loan_requests","active_loans","insurance","promo_codes","daily_sale","daily_sale_used","last_sale_reset","battle_reports","admin_session","reports","alliance_logs","user_ips","phonebook_cache","battle_chance_cache"]:
                    if key not in loaded:
                        if key in ["statements","transfers","battles","news","card_requests","banned_kingdoms","spy_requests","loan_requests","reports"]:
                            loaded[key] = []
                        elif key in ["waiting_for","last_tax_collection","alliances","active_wars","daily_missions","last_gold_snapshot","player_rank_xp","last_food_consumption","daily_attacks","daily_transfers","attack_history","registration_history","player_achievements","daily_login_streak","last_login_date","admin_reports","defense_history","defense_protection","last_maintenance","active_loans","insurance","promo_codes","daily_sale","daily_sale_used","battle_reports","admin_session","alliance_logs","user_ips","phonebook_cache","battle_chance_cache"]:
                            loaded[key] = {}
                        else:
                            loaded[key] = {}
                loaded.setdefault("admin_username", None)
                loaded.setdefault("admin_bale_username", "wzxqrmt")
                loaded.setdefault("last_gold_snapshot_time", time.time())
                loaded.setdefault("war_enabled", True)
                loaded.setdefault("phonebook_cache_time", 0)
                for pid, p in loaded.get("players", {}).items():
                    for key in ["reputation","catapult","war_elephant","alchemist","sword","lance","longbow","siege_tower","war_drum","shield","armor","wall","tower","moat","gold_mine","oil_rig","trade_post","happiness","spy_quota","last_transfer_time","last_attack_time","last_harvest_time","battles_won","defenses_won","total_gold_earned","total_units_trained","total_buildings_built","loan_defaults","promo_codes_used","daily_sale_purchases"]:
                        p.setdefault(key, 0 if key != "happiness" else 75)
                    p.setdefault("daily_mission_progress", {})
                    p.setdefault("last_wheel_date", "")
                    p.setdefault("registration_time", time.time())
                    p.setdefault("promo_codes_used", [])
                    p.setdefault("daily_sale_purchases", {})
                    for old_key, new_key in [("houses","house"),("farms","farm"),("workshops","workshop"),("hospitals","hospital"),("taverns","tavern"),("markets","market")]:
                        if old_key in p:
                            p.setdefault(new_key, 0)
                            p[new_key] += p.pop(old_key)
                        else:
                            p.setdefault(new_key, 0)
                for aid, ally in loaded.get("alliances", {}).items():
                    ally.setdefault("treasury_gold", 0)
                    ally.setdefault("treasury_food", 0)
                    ally.setdefault("description", "")
                    ally.setdefault("emblem", "🏰")
                    ally.setdefault("member_roles", {})
                    ally.setdefault("pending_requests", [])
                    if ally.get("leader_id"):
                        ally["member_roles"][ally["leader_id"]] = "leader"
                    for m in ally.get("members", []):
                        if m not in ally["member_roles"]:
                            ally["member_roles"][m] = "member"
                game_state.update(loaded)
    except Exception as e:
        log_error(f"خطا در بارگذاری: {e}")
        save_data()

def get_player_rank(user_id):
    xp = game_state.get("player_rank_xp", {}).get(str(user_id), 0)
    for level in sorted(COMMANDER_RANKS.keys(), reverse=True):
        if xp >= COMMANDER_RANKS[level]["xp_required"]:
            return level
    return 1

def get_rank_bonus_desc(rank):
    if rank <= 18:
        return COMMANDER_RANKS[rank].get("desc", "")
    return ""

def get_reputation_discount(reputation):
    if reputation < 0:
        return 0
    elif reputation < 50:
        return 0
    elif reputation < 150:
        return 2
    elif reputation < 400:
        return 5
    elif reputation < 1000:
        return 8
    else:
        return 12

def get_discounted_price(price, reputation):
    discount = get_reputation_discount(reputation)
    return int(price * (100 - discount) / 100)

def add_xp(user_id, amount):
    uid = str(user_id)
    old_rank = get_player_rank(user_id)
    game_state.setdefault("player_rank_xp", {})[uid] = game_state.get("player_rank_xp", {}).get(uid, 0) + amount
    new_rank = get_player_rank(user_id)
    if new_rank > old_rank:
        rank_data = COMMANDER_RANKS[new_rank]
        guide = APEX_GUIDE.get(new_rank, "")
        desc = get_rank_bonus_desc(new_rank)
        safe_send(int(user_id), f"🎖️ *ارتقا درجه!*\n\n{guide}\n\n🏆 درجه جدید: {rank_data['emoji']} *{rank_data['name']}*\n💰 پاداش: {rank_data['bonus']*100} طلا\n✨ پاداش ویژه: {desc}")
        p = game_state["players"].get(uid)
        if p:
            p["gold"] += rank_data["bonus"] * 100
        check_achievements(user_id)
    save_data()

def get_building_price(player_id, bld):
    p = game_state["players"].get(str(player_id))
    if not p:
        return PRICES.get(bld, 500)
    current = p.get(bld, 0)
    base_price = PRICES.get(bld, 500)
    if bld in ["gold_mine", "oil_rig", "trade_post"]:
        return base_price + max(0, (current - 10) * 200)
    return base_price

def consume_daily_food():
    now = time.time()
    for pid, p in game_state["players"].items():
        last_consumption = game_state.get("last_food_consumption", {}).get(pid, 0)
        if now - last_consumption >= 24 * 3600:
            food_needed = p.get("population", 0) * FOOD_PER_CITIZEN
            old_food = p.get("food", 0)
            p["food"] = max(0, old_food - food_needed)
            game_state.setdefault("last_food_consumption", {})[pid] = now
            if old_food < food_needed:
                p["happiness"] = max(0, p.get("happiness", 75) - 15)
                safe_send(int(pid), f"⚠️ *قحطی!*\n🍞 نیاز: {food_needed} | موجودی: {old_food}\n😊 روحیه ۱۵٪ کاهش یافت.")
            else:
                p["happiness"] = min(100, p.get("happiness", 75) + 5)
    save_data()

def reset_daily_sale():
    today = date.today().isoformat()
    last_reset = game_state.get("last_sale_reset", "")
    if last_reset != today:
        game_state["daily_sale"] = {}
        game_state["daily_sale_used"] = {}
        game_state["last_sale_reset"] = today
        save_data()

def reset_daily_attacks():
    today = date.today().isoformat()
    last_reset = game_state.get("last_attack_reset_date", "")
    if last_reset != today:
        game_state["daily_attacks"] = {}
        game_state["daily_transfers"] = {}
        game_state["attack_history"] = {}
        game_state["defense_history"] = {}
        game_state["defense_protection"] = {}
        game_state["last_attack_reset_date"] = today
        save_data()

def is_newbie_protected(user_id):
    p = game_state["players"].get(str(user_id))
    if not p:
        return False
    return (time.time() - p.get("registration_time", 0)) < (NEWBIE_PROTECTION_HOURS * 3600)

def is_defense_protected(user_id):
    recent = game_state.get("defense_history", {}).get(str(user_id), [])
    recent = [t for t in recent if time.time() - t < DEFENSE_PROTECTION_HOURS * 3600]
    return len(recent) >= MAX_DEFENSES_BEFORE_PROTECTION

def add_battle_report(user_id, report_data):
    reports = game_state.setdefault("battle_reports", {}).setdefault(str(user_id), [])
    reports.append(report_data)
    if len(reports) > 20:
        game_state["battle_reports"][str(user_id)] = reports[-20:]
    save_data()

def add_alliance_log(aid, action, user_id, details=""):
    game_state.setdefault("alliance_logs", {}).setdefault(aid, []).append({
        "time": time.time(),
        "action": action,
        "user_id": user_id,
        "details": details
    })
    if len(game_state["alliance_logs"][aid]) > 100:
        game_state["alliance_logs"][aid] = game_state["alliance_logs"][aid][-100:]
    save_data()

def check_achievements(user_id):
    uid = str(user_id)
    p = game_state["players"].get(uid)
    if not p:
        return
    achievements = game_state.setdefault("player_achievements", {}).setdefault(uid, {})
    
    battles_won = p.get("battles_won", 0)
    defenses_won = p.get("defenses_won", 0)
    total_transfers = len([t for t in game_state.get("transfers", []) if t["from"] == uid])
    total_buildings = p.get("total_buildings_built", 0)
    rank = get_player_rank(user_id)
    alliance_members = 0
    aid, ally = get_player_alliance(user_id)
    if ally:
        alliance_members = len(ally["members"])
    days_played = (time.time() - p.get("registration_time", 0)) // 86400
    
    attacks_with_vikings = 0
    attacks_with_archers = 0
    attacks_with_catapult = 0
    
    checks = {
        "first_blood": battles_won >= 1,
        "warrior_10": battles_won >= 10,
        "warrior_50": battles_won >= 50,
        "warrior_100": battles_won >= 100,
        "defender_10": defenses_won >= 10,
        "millionaire": p.get("total_gold_earned", 0) >= 1000000,
        "builder_20": total_buildings >= 20,
        "trainer_50": p.get("total_units_trained", 0) >= 50,
        "rank_10": rank >= 10,
        "rank_18": rank >= 18,
        "sword_master": attacks_with_vikings >= 50,
        "sniper": attacks_with_archers >= 30,
        "artillery": attacks_with_catapult >= 20,
        "invincible": defenses_won >= 50,
        "merchant": total_transfers >= 100,
        "master_builder": total_buildings >= 100,
        "commander": rank >= 15,
        "conqueror": p.get("total_enemies_killed", 0) >= 10000,
        "diplomat": alliance_members >= 100,
        "veteran": days_played >= 100
    }
    
    for ach_id, achieved in checks.items():
        if achieved and not achievements.get(ach_id, False):
            achievements[ach_id] = True
            ach_data = ACHIEVEMENTS[ach_id]
            p["reputation"] = p.get("reputation", 0) + ach_data["reward"]
            safe_send(int(user_id), f"🏆 *دستاورد جدید: {ach_data['emoji']} {ach_data['name']}*\n\n{ach_data['desc']}\n\n⭐ +{ach_data['reward']} اعتبار")
    save_data()

def check_daily_login(user_id):
    uid = str(user_id)
    today = date.today().isoformat()
    last_login = game_state.get("last_login_date", {}).get(uid, "")
    if last_login == today:
        return
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    streak = game_state.get("daily_login_streak", {}).get(uid, 0)
    streak = streak + 1 if last_login == yesterday else 1
    game_state.setdefault("daily_login_streak", {})[uid] = streak
    game_state.setdefault("last_login_date", {})[uid] = today
    rewards = {1: (200, 100), 2: (400, 200), 3: (600, 300), 4: (800, 400), 5: (1200, 600), 6: (1600, 800), 7: (2500, 1500)}
    gold_reward, food_reward = rewards.get(streak, (200, 100))
    p = game_state["players"].get(uid)
    if p:
        p["gold"] += gold_reward
        p["food"] += food_reward
    save_data()
    safe_send(int(user_id), f"📅 *پاداش روز {streak}*\n\n💰 {gold_reward} طلا\n🌾 {food_reward} غذا\n🔥 روزهای متوالی: {streak}")

def calculate_happiness(player):
    h = 50
    h += player.get("tavern",0)*3 + player.get("hospital",0)*2 + player.get("market",0)*1 + player.get("trade_post",0)*2
    food_per = player["food"] / max(1, player["population"])
    if food_per > 2:
        h += 10
    elif food_per < 1:
        h -= 10
    gold_per = player["gold"] / max(1, player["population"])
    if gold_per > 100:
        h += 5
    elif gold_per < 10:
        h -= 5
    return max(0, min(100, h))

def calculate_power(player, units=None, is_attacker=True):
    try:
        if units is None:
            units = player
        base = 0
        for u, c in units.items():
            if u in UNIT_POWER and c:
                base += UNIT_POWER[u] * c
        if is_attacker:
            if player.get("war_drum",0):
                base *= (1 + 0.2 * player["war_drum"])
            for u in ["vikings","knights","archers","catapult"]:
                if u == "vikings" and player.get("sword",0):
                    base += UNIT_POWER[u] * units.get(u,0) * 0.5 * player["sword"]
                elif u == "knights" and player.get("lance",0):
                    base += UNIT_POWER[u] * units.get(u,0) * 0.5 * player["lance"]
                elif u == "archers" and player.get("longbow",0):
                    base += UNIT_POWER[u] * units.get(u,0) * 0.5 * player["longbow"]
                elif u == "catapult" and player.get("siege_tower",0):
                    base += UNIT_POWER[u] * units.get(u,0) * 0.8 * player["siege_tower"]
        return int(base)
    except Exception as e:
        log_error(f"calculate_power error: {e}")
        return 0

def calculate_defense_power(player):
    base = calculate_power(player, is_attacker=False)
    bonus = 1.0
    if player.get("wall",0):
        bonus += 0.2 * player["wall"]
    if player.get("tower",0):
        bonus += 0.3 * player["tower"]
    reduction = 1.0
    if player.get("shield",0):
        reduction -= 0.1 * player["shield"]
    if player.get("armor",0):
        reduction -= 0.15 * player["armor"]
    hospital_reduction = 1.0
    if player.get("hospital",0):
        hospital_reduction = max(0.1, 1.0 - player["hospital"] * 0.2)
    reduction = max(0.1, reduction * hospital_reduction)
    return int(base * bonus), reduction

def calculate_income(player):
    gold = 0
    food = 0
    for bld, inc in BUILDING_INCOME.items():
        c = player.get(bld,0)
        gold += inc["gold"] * c
        food += inc["food"] * c
    tavern_bonus = 1.0
    if player.get("tavern",0):
        tavern_bonus = 1.0 + player["tavern"] * 0.1
    return int(gold * tavern_bonus), int(food * tavern_bonus)

def get_maintenance_penalty(player_id):
    last_m = game_state.get("last_maintenance", {}).get(str(player_id), 0)
    if time.time() - last_m > MAINTENANCE_INTERVAL * 24 * 3600:
        return MAINTENANCE_PENALTY
    return 1.0

def get_player_alliance(player_id):
    for aid, ally in game_state["alliances"].items():
        if str(player_id) in ally["members"]:
            return aid, ally
    return None, None

def is_player_in_war(player_id):
    for key, war in game_state["active_wars"].items():
        if war["attacker"] == str(player_id) or war["defender"] == str(player_id):
            return True, war
    return False, None

def clean_expired_wars():
    now = time.time()
    expired = [key for key, war in game_state["active_wars"].items() if now - war["start"] > war["duration"]]
    for key in expired:
        del game_state["active_wars"][key]
    if expired:
        save_data()

def check_loans():
    now = time.time()
    for loan_id, loan in list(game_state.get("active_loans", {}).items()):
        if now > loan["due_date"] and not loan.get("paid", False):
            player = game_state["players"].get(loan["player_id"])
            if player and player["gold"] >= loan["amount_due"]:
                player["gold"] -= loan["amount_due"]
                loan["paid"] = True
                safe_send(int(loan["player_id"]), f"💰 وام {loan['amount_due']} طلا به صورت خودکار از حسابت کسر شد.")
            elif player:
                player["reputation"] = player.get("reputation", 0) - 100
                player["loan_defaults"] = player.get("loan_defaults", 0) + 1
                safe_send(int(loan["player_id"]), f"⚠️ نتونستی وامت رو پس بدی! ۱۰۰ اعتبار از دست دادی.")
                safe_send(ADMIN_ID, f"⚠️ {player['kingdom_name']} وام {loan['amount_due']} طلا رو پس نداد! (تعداد نکول: {player.get('loan_defaults', 0)})")
                loan["paid"] = True
            else:
                loan["paid"] = True
    completed_loans = [loan_id for loan_id, loan in game_state.get("active_loans", {}).items() if loan.get("paid", False)]
    for loan_id in completed_loans:
        del game_state["active_loans"][loan_id]
    save_data()

def safe_send(chat_id, text, reply_markup=None):
    try:
        data = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
        if reply_markup:
            data["reply_markup"] = reply_markup
        if len(text) > 4000:
            text = text[:3997] + "..."
            data["text"] = text
        return requests.post(BASE_URL + "sendMessage", json=data, timeout=10).json()
    except Exception as e:
        log_error(f"safe_send: {e}")
        return {"ok": False}

# ==================== کلاس اصلی ربات ====================
class CrownCrossBot:
    def __init__(self):
        self.last_update_id = 0
        load_data()
        self.fetch_admin_username()
        print("⚔️ ماتریکس وار - نسخه مدرن نظامی")
        print(f"🔗 {BOT_LINK}")
        print(f"👥 {len(game_state['players'])} پایگاه")
        print(f"🏰 {len(game_state['alliances'])} اتحاد")

    def fetch_admin_username(self):
        try:
            res = self.api_request("getChat", {"chat_id": ADMIN_ID})
            if res.get("ok"):
                game_state["admin_username"] = res["result"].get("username")
                print(f"👤 ادمین: @{game_state['admin_username']}")
        except Exception as e:
            log_error(f"fetch_admin_username: {e}")

    def api_request(self, method, data=None, max_retries=3):
        for attempt in range(max_retries):
            try:
                url = BASE_URL + method
                if data:
                    r = requests.post(url, json=data, timeout=20)
                else:
                    r = requests.get(url, timeout=20)
                if r.status_code == 429:
                    time.sleep(int(r.headers.get("Retry-After", 10)))
                    continue
                return r.json()
            except Exception as e:
                if attempt < max_retries - 1:
                    time.sleep(2)
        return {"ok": False}

    def check_channel_membership(self, user_id):
        for chan in CHANNELS:
            res = self.api_request("getChatMember", {"chat_id": chan, "user_id": int(user_id)})
            if not res.get("ok") or res["result"].get("status") in ["left", "kicked"]:
                return False
        return True

    def send_join_channel_message(self, user_id):
        txt = "⚠️ برای استفاده از ربات باید در کانال‌های زیر عضو باشید:\n\n"
        kb = []
        for i in range(len(CHANNELS)):
            txt += f"🔹 {CHANNELS[i]}\n"
            kb.append([{"text": f"🔹 کانال {i+1}", "url": CHANNELS_LINK[i]}])
        txt += "\nپس از عضویت، روی دکمه زیر بزنید."
        kb.append([{"text": "✅ عضو شدم", "callback_data": "check_join"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def get_cached_or_calc(self, user_id):
        cached = get_cached_power(user_id)
        if cached:
            return cached
        p = game_state["players"][str(user_id)]
        off = calculate_power(p, is_attacker=True)
        defe, _ = calculate_defense_power(p)
        ginc, finc = calculate_income(p)
        set_cached_power(user_id, off, defe, ginc, finc)
        return off, defe, ginc, finc

    def send_message(self, chat_id, text, reply_markup=None):
        data = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
        if reply_markup:
            data["reply_markup"] = reply_markup
        if len(text) > 4000:
            text = text[:3997] + "..."
            data["text"] = text
        return self.api_request("sendMessage", data)

    def edit_message(self, chat_id, message_id, text, reply_markup=None):
        data = {"chat_id": chat_id, "message_id": message_id, "text": text, "parse_mode": "HTML"}
        if reply_markup:
            data["reply_markup"] = reply_markup
        if len(text) > 4000:
            text = text[:3997] + "..."
            data["text"] = text
        return self.api_request("editMessageText", data)

    def answer_callback(self, callback_id, text="", alert=False):
        return self.api_request("answerCallbackQuery", {"callback_query_id": callback_id, "text": text, "show_alert": alert})
    # ==================== منوهای اصلی (نسخه بهینه‌شده) ====================
    def main_menu(self, user_id):
        if str(user_id) not in game_state["players"]:
            return None
        p = game_state["players"][str(user_id)]
        p["happiness"] = calculate_happiness(p)
        off, defe, ginc, finc = self.get_cached_or_calc(user_id)
        maint_penalty = get_maintenance_penalty(user_id)
        loan_active = any(not loan.get("paid", False) for loan in game_state.get("active_loans", {}).values() if loan["player_id"] == str(user_id))
        insurance_active = game_state.get("insurance", {}).get(str(user_id), 0) > time.time()
        aid, ally = get_player_alliance(user_id)
        rank = get_player_rank(user_id)
        rank_data = COMMANDER_RANKS[rank]
        xp = game_state.get("player_rank_xp", {}).get(str(user_id), 0)
        rep = p.get("reputation", 0)
        discount = get_reputation_discount(rep)
        daily_attacks = game_state.get("daily_attacks", {}).get(str(user_id), 0)
        last_tax = game_state["last_tax_collection"].get(str(user_id), 0)
        tax_av = time.time() - last_tax >= 7 * 24 * 3600
        food_warning = "\n⚠️ *هشدار:* غذای کافی نداری!" if p["food"] < p["population"] * FOOD_PER_CITIZEN else ""
        discount_text = f"\n🛍️ تخفیف اعتبار: {discount}٪" if discount > 0 else ""
        protected_text = "\n🛡️ *حفاظت شده*" if is_newbie_protected(user_id) else ""
        defense_protected_text = "\n🛡️ *محافظت دفاعی*" if is_defense_protected(user_id) else ""
        loan_text = "\n🏦 *وام فعال داری!*" if loan_active else ""
        insurance_text = "\n🛡️ *بیمه فعاله*" if insurance_active else ""
        maint_text = "\n⚠️ *ساختمان‌ها نیاز به تعمیر دارن!*" if maint_penalty < 1.0 else ""
        streak = game_state.get("daily_login_streak", {}).get(str(user_id), 0)
        streak_text = f"\n🔥 روز متوالی: {streak}" if streak > 1 else ""
        barracks_limit = p.get("barracks", 0) * 30
        pop_limit = p["population"] // 100 * 5
        force_limit = barracks_limit + pop_limit
        total_force = sum(p.get(u, 0) for u in UNIT_POWER)
        limit_text = f"\n👥 سقف نیرو: {total_force}/{force_limit}" if force_limit > 0 else ""
        
        pending_tickets = len([t for t in game_state.get("tickets", []) if t["user_id"] == str(user_id) and t["status"] == "answered" and not t.get("viewed", False)])
        ticket_text = f"\n🎫 تیکت پاسخ داده نشده: {pending_tickets}" if pending_tickets > 0 else ""
        
        unread_notifications = len([n for n in game_state.get("notifications", {}).get(str(user_id), []) if not n.get("read", False)])
        notif_text = f"\n🔔 اعلان جدید: {unread_notifications}" if unread_notifications > 0 else ""
        
        rank_bonus_attacks = 0
        if rank >= 3:
            rank_bonus_attacks += 1
        if rank >= 6:
            rank_bonus_attacks += 2
        if rank >= 9:
            rank_bonus_attacks += 3
        if rank >= 12:
            rank_bonus_attacks += 4
        if rank >= 15:
            rank_bonus_attacks += 5
        if rank >= 18:
            rank_bonus_attacks += 10
        max_attacks_with_bonus = MAX_ATTACKS_PER_DAY + rank_bonus_attacks
        
        text = (f"✨ *{p['kingdom_name']}* ✨\n{rank_data['emoji']} {p['player_name']} | {rank_data['name']}\n"
                f"⭐ اعتبار: {rep} | XP: {xp:,}{discount_text}{streak_text}\n"
                f"⚔️ حملات امروز: {daily_attacks}/{max_attacks_with_bonus}{protected_text}{defense_protected_text}{loan_text}{insurance_text}{maint_text}{limit_text}\n"
                f"🔹━━━━━━━━━━━━━━🔹\n💰 طلا: {p['gold']:,}\n🌾 غذا: {p['food']:,}\n"
                f"⚔️ قدرت تهاجمی: {off:,}\n🛡️ قدرت دفاعی: {defe:,}\n😊 روحیه: {p['happiness']}%\n"
                f"🏰 اتحاد: {ally['name'] if ally else '⛔️ ندارد'}\n👥 جمعیت: {p['population']:,}\n"
                f"📈 درآمد خالص: +{ginc} طلا, +{finc} غذا\n"
                f"🍞 مصرف روزانه: {p['population'] * FOOD_PER_CITIZEN} غذا\n"
                f"🔸━━━━━━━━━━━━━━🔸\n💰 مالیات: {'✅' if tax_av else '⏳ هفته آینده'}{food_warning}{ticket_text}{notif_text}")
        
        kb = [
            [{"text": "⚔️ نبرد", "callback_data": "menu_battle"}, {"text": "🏗️ ساختمان", "callback_data": "menu_build"}],
            [{"text": "🏰 اتحاد", "callback_data": "menu_alliance"}, {"text": "💰 اقتصاد", "callback_data": "menu_economy"}],
            [{"text": "⚔️ ارتش", "callback_data": "menu_army"}, {"text": "🕵️ جاسوسی", "callback_data": "menu_spy"}],
            [{"text": "🏆 رتبه‌بندی", "callback_data": "menu_rank"}, {"text": "🤝 رفرال", "callback_data": "menu_referral"}],
            [{"text": "📖 راهنما", "callback_data": "menu_help"}, {"text": "🛒 فروشگاه", "callback_data": "menu_shop"}],
            [{"text": "🪖 گروهبان Apex", "callback_data": "menu_apex"}, {"text": "📦 امکانات ویژه", "callback_data": "menu_special"}],
            [{"text": "⚙️ تنظیمات", "callback_data": "menu_settings"}, {"text": "📰 اخبار", "callback_data": "menu_news"}],
            [{"text": "📞 ارتباط با سازنده", "callback_data": "menu_support"}, {"text": "📢 بیانیه", "callback_data": "menu_statement"}],
            [{"text": "📊 نظرسنجی", "callback_data": "menu_polls"}, {"text": "📋 ماموریت", "callback_data": "daily_missions_menu"}, {"text": "🔄 تازه‌سازی", "callback_data": "refresh"}]
        ]
        if str(user_id) == str(ADMIN_ID):
            kb.append([{"text": "👑 پنل مدیریت", "callback_data": "menu_admin"}])
        
        return {"text": text, "reply_markup": {"inline_keyboard": kb}}

    # ==================== سیستم کد تخفیف ====================
    def create_promo_code(self, admin_id, discount_percent, max_uses, expire_days):
        if admin_id != ADMIN_ID:
            return
        code = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=8))
        expire_time = time.time() + expire_days * 86400
        game_state["active_promo"] = {
            "code": code,
            "discount": discount_percent,
            "max_uses": max_uses,
            "used_count": 0,
            "expire_time": expire_time,
            "created_by": admin_id,
            "created_at": time.time()
        }
        save_data()
        safe_send(admin_id, f"✅ کد تخفیف ساخته شد:\n🔖 {code}\n💸 {discount_percent}٪ تخفیف\n👥 ظرفیت: {max_uses} نفر\n⏳ اعتبار: {expire_days} روز")

    def get_active_promo(self):
        promo = game_state.get("active_promo")
        if not promo:
            return None
        if promo.get("used_count", 0) >= promo.get("max_uses", 0):
            del game_state["active_promo"]
            save_data()
            return None
        if promo.get("expire_time", 0) < time.time():
            del game_state["active_promo"]
            save_data()
            return None
        return promo

    def get_user_promo_code(self, user_id):
        promo = self.get_active_promo()
        if not promo:
            return None
        user_promo = game_state.get("user_promo_code", {}).get(str(user_id))
        if user_promo:
            return user_promo
        code = promo["code"]
        game_state.setdefault("user_promo_code", {})[str(user_id)] = code
        save_data()
        return code

    def apply_promo_discount(self, user_id, code, price):
        promo = self.get_active_promo()
        if not promo:
            return None, "هیچ کد تخفیف فعالی وجود ندارد"
        if promo["code"] != code:
            return None, "کد تخفیف نامعتبر است"
        used_users = game_state.get("promo_used_users", [])
        if str(user_id) in used_users:
            return None, "شما قبلاً از این کد تخفیف استفاده کرده‌اید"
        discounted_price = int(price * (100 - promo["discount"]) / 100)
        return discounted_price, None

    def use_promo_code(self, user_id, code):
        promo = self.get_active_promo()
        if not promo:
            return False, "هیچ کد تخفیف فعالی وجود ندارد"
        if promo["code"] != code:
            return False, "کد تخفیف نامعتبر است"
        used_users = game_state.get("promo_used_users", [])
        if str(user_id) in used_users:
            return False, "شما قبلاً از این کد تخفیف استفاده کرده‌اید"
        used_users.append(str(user_id))
        game_state["promo_used_users"] = used_users
        promo["used_count"] = promo.get("used_count", 0) + 1
        if promo["used_count"] >= promo["max_uses"]:
            del game_state["active_promo"]
        save_data()
        return True, f"✅ کد تخفیف اعمال شد! {promo['discount']}٪ تخفیف گرفتید."

    # ==================== سیستم بانک ====================
    def bank_menu(self, user_id):
        txt = "🏦 *بانک مرکزی*\n━━━━━━━━━━━━━━━━\n\n"
        txt += "💰 درخواست وام بانکی (نیاز به تأیید مدیریت)\n"
        txt += "📈 حساب قرض‌الحسنه (نیاز به تأیید مدیریت)\n"
        promo = self.get_active_promo()
        if promo:
            remaining = promo["max_uses"] - promo["used_count"]
            txt += f"\n🎁 کد تخفیف فعال (فقط {remaining} نفر باقی مانده)"
        else:
            txt += "\n🎁 کد تخفیف فعالی وجود ندارد"
        kb = [
            [{"text": "💰 درخواست وام بانکی", "callback_data": "bank_loan_menu"}],
            [{"text": "📈 حساب قرض‌الحسنه", "callback_data": "bank_qard_menu"}],
        ]
        if promo:
            kb.append([{"text": "🎁 دریافت کد تخفیف", "callback_data": "get_promo_code"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_economy"}])
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def get_promo_code_for_user(self, user_id):
        promo = self.get_active_promo()
        if not promo:
            self.send_message(user_id, "🎁 هیچ کد تخفیف فعالی وجود ندارد.")
            return
        used_users = game_state.get("promo_used_users", [])
        if str(user_id) in used_users:
            self.send_message(user_id, "❌ شما قبلاً از کد تخفیف استفاده کرده‌اید.")
            return
        user_code = self.get_user_promo_code(user_id)
        remaining = promo["max_uses"] - promo["used_count"]
        self.send_message(user_id, f"🎁 *کد تخفیف شما*\n━━━━━━━━━━━━━━━━\n🔖 کد: `{user_code}`\n💸 تخفیف: {promo['discount']}٪\n👥 فقط {remaining} نفر دیگر فرصت دارند!\n\n💰 در فروشگاه تجهیزات و ساختمان‌ها از این کد استفاده کنید.")

    # ==================== وام بانکی ====================
    def bank_loan_menu(self, user_id):
        p = game_state["players"][str(user_id)]
        active_loan = any(not l.get("paid", False) for l in game_state.get("active_loans", {}).values() if l["player_id"] == str(user_id))
        if active_loan:
            self.send_message(user_id, "❌ شما یک وام فعال دارید. ابتدا آن را تسویه کنید.")
            return
        txt = "💰 *درخواست وام بانکی* (نیاز به تأیید مدیریت)\n━━━━━━━━━━━━━━━━\n"
        txt += "مبلغ مورد نظر را انتخاب کنید:\n\n"
        txt += "• ۱۰,۰۰۰ طلا (بازپرداخت ۱۱,۰۰۰ - ۵ روز)\n"
        txt += "• ۲۵,۰۰۰ طلا (بازپرداخت ۲۸,۷۵۰ - ۱۰ روز)\n"
        txt += "• ۵۰,۰۰۰ طلا (بازپرداخت ۶۰,۰۰۰ - ۲۰ روز)\n"
        kb = [
            [{"text": "۱۰,۰۰۰ طلا", "callback_data": "bank_loan_request_10000"}],
            [{"text": "۲۵,۰۰۰ طلا", "callback_data": "bank_loan_request_25000"}],
            [{"text": "۵۰,۰۰۰ طلا", "callback_data": "bank_loan_request_50000"}],
            [{"text": "🔙 بازگشت", "callback_data": "bank_menu"}]
        ]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def request_bank_loan(self, user_id, amount):
        p = game_state["players"][str(user_id)]
        if p.get("loan_defaults", 0) >= 3:
            self.send_message(user_id, "❌ شما ۳ بار وام را پس ندادید. ممنوع‌الوام هستید.")
            return
        loan_id = str(int(time.time()))
        interest_rates = {10000: 0.10, 25000: 0.15, 50000: 0.20}
        days = {10000: 5, 25000: 10, 50000: 20}
        interest = interest_rates.get(amount, 0.20)
        duration_days = days.get(amount, 20)
        amount_due = int(amount * (1 + interest))
        game_state.setdefault("loan_requests", []).append({
            "id": loan_id,
            "player_id": str(user_id),
            "amount": amount,
            "amount_due": amount_due,
            "request_time": time.time(),
            "due_date": time.time() + duration_days * 86400,
            "processed": False,
            "paid": False,
            "type": "bank_loan"
        })
        save_data()
        safe_send(ADMIN_ID, f"🏦 درخواست وام بانکی جدید:\n👤 {p['kingdom_name']}\n💰 {amount:,} طلا\n📅 بازپرداخت: {amount_due:,} طلا\n🆔 {loan_id}")
        self.send_message(user_id, f"✅ درخواست وام {amount:,} طلا به مدیریت ارسال شد. منتظر تأیید باشید.")

    # ==================== حساب قرض‌الحسنه ====================
    def bank_qard_menu(self, user_id):
        txt = "📈 *حساب قرض‌الحسنه* (نیاز به تأیید مدیریت)\n━━━━━━━━━━━━━━━━\n\n"
        txt += "می‌توانید به سایر بازیکنان قرض دهید یا از آنها قرض بگیرید.\n\n"
        txt += "• قرض دادن: مبلغ ۱,۰۰۰ تا ۱۰۰,۰۰۰ طلا\n"
        txt += "• مدت بازپرداخت: ۱ تا ۳۰ روز\n"
        txt += "• کارمزد بانک: ۱٪ از مبلغ قرض\n"
        txt += "• بدون سود (قرض‌الحسنه)\n"
        kb = [
            [{"text": "💸 قرض دادن", "callback_data": "bank_qard_give"}],
            [{"text": "💰 قرض گرفتن", "callback_data": "bank_qard_take"}],
            [{"text": "📋 درخواست‌های من", "callback_data": "bank_qard_my_requests"}],
            [{"text": "🔙 بازگشت", "callback_data": "bank_menu"}]
        ]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def request_qard_give(self, user_id, target_name, amount, days):
        if amount < 1000 or amount > 100000:
            self.send_message(user_id, "❌ مبلغ باید بین ۱,۰۰۰ تا ۱۰۰,۰۰۰ طلا باشد.")
            return
        if days < 1 or days > 30:
            self.send_message(user_id, "❌ مدت بازپرداخت باید بین ۱ تا ۳۰ روز باشد.")
            return
        p = game_state["players"][str(user_id)]
        if p["gold"] < amount:
            self.send_message(user_id, "❌ طلا کافی نیست.")
            return
        target_id_num, target = self.search_country_by_name(target_name)
        if not target_id_num:
            self.send_message(user_id, "❌ بازیکن یافت نشد.")
            return
        if target_id_num == str(user_id):
            self.send_message(user_id, "❌ نمی‌توانید به خودتان قرض دهید.")
            return
        request_id = str(int(time.time()))
        game_state.setdefault("qard_requests", []).append({
            "id": request_id,
            "lender_id": str(user_id),
            "borrower_id": target_id_num,
            "amount": amount,
            "days": days,
            "fee": int(amount * 0.01),
            "status": "pending",
            "time": time.time()
        })
        save_data()
        safe_send(ADMIN_ID, f"📈 درخواست قرض‌الحسنه جدید:\n👤 وام‌دهنده: {p['kingdom_name']}\n👤 وام‌گیرنده: {target['kingdom_name']}\n💰 مبلغ: {amount:,} طلا\n📅 مدت: {days} روز\n🆔 {request_id}")
        self.send_message(user_id, f"✅ درخواست قرض به {target['kingdom_name']} ارسال شد. منتظر تأیید مدیریت باشید.")

    def approve_qard_request(self, user_id, request_id):
        for req in game_state.get("qard_requests", []):
            if req["id"] == request_id and req["status"] == "pending":
                req["status"] = "approved"
                lender = game_state["players"][req["lender_id"]]
                borrower = game_state["players"][req["borrower_id"]]
                lender["gold"] -= req["amount"]
                borrower["gold"] += (req["amount"] - req["fee"])
                game_state.setdefault("active_qards", {})[request_id] = {
                    "lender_id": req["lender_id"],
                    "borrower_id": req["borrower_id"],
                    "amount": req["amount"],
                    "due_date": time.time() + req["days"] * 86400,
                    "paid": False
                }
                save_data()
                safe_send(int(req["lender_id"]), f"✅ درخواست قرض شما تأیید شد!\n💰 {req['amount']:,} طلا از حسابت کسر شد.")
                safe_send(int(req["borrower_id"]), f"✅ قرض شما تأیید شد!\n💰 {req['amount'] - req['fee']:,} طلا به حسابت اضافه شد.\n📅 باید ظرف {req['days']} روز بازپرداخت کنید.")
                self.send_message(user_id, f"✅ درخواست قرض تأیید شد.")
                return True
        self.send_message(user_id, "❌ درخواست یافت نشد.")
        return False

    # ==================== محدودیت نرخ درخواست (Rate Limiting) ====================
    RATE_LIMIT = {}
    RATE_LIMIT_WINDOW = 1
    RATE_LIMIT_MAX = 3

    def check_rate_limit(self, user_id):
        if user_id == ADMIN_ID:
            return True
        now = time.time()
        if user_id not in self.RATE_LIMIT:
            self.RATE_LIMIT[user_id] = []
        self.RATE_LIMIT[user_id] = [t for t in self.RATE_LIMIT[user_id] if now - t < self.RATE_LIMIT_WINDOW]
        if len(self.RATE_LIMIT[user_id]) >= self.RATE_LIMIT_MAX:
            return False
        self.RATE_LIMIT[user_id].append(now)
        return True

    # ==================== دکوراتور ادمین ====================
    def require_admin(func):
        def wrapper(self, user_id, *args, **kwargs):
            if user_id != ADMIN_ID:
                return None
            return func(self, user_id, *args, **kwargs)
        return wrapper

    # ==================== Enum برای WaitingFor ====================
    class WaitType:
        KINGDOM_NAME = "kingdom_name"
        BULK_TRAIN = "bulk_train"
        BULK_BUY = "bulk_buy"
        BULK_BUILD = "bulk_build"
        ALLIANCE_NAME = "alliance_name"
        ALLIANCE_DEPOSIT_GOLD = "alliance_deposit_gold"
        ALLIANCE_DEPOSIT_FOOD = "alliance_deposit_food"
        ALLIANCE_INVITE = "alliance_invite"
        ALLIANCE_WAR = "alliance_war"
        ALLIANCE_ROLES = "alliance_roles"
        ALLIANCE_DESCRIPTION = "alliance_description"
        ALLIANCE_EMBLEM = "alliance_emblem"
        ALLIANCE_LEAVE = "alliance_leave"
        TRANSFER_OUTSIDE_NAME = "transfer_outside_name"
        TRANSFER_OUTSIDE_AMOUNT = "transfer_outside_amount"
        STATEMENT = "statement"
        NEW_TICKET = "new_ticket"
        REPORT_VIOLATION = "report_violation"
        ADMIN_PASSWORD = "admin_password"
        ADMIN_BROADCAST = "admin_broadcast_msg"
        ADMIN_NEWS = "admin_news"
        ADMIN_MODIFY = "admin_modify"
        ADMIN_RENAME = "admin_rename"
        ADMIN_BAN = "admin_ban"
        ADMIN_UNBAN = "admin_unban"
        ADMIN_DELETE = "admin_delete"
        ADMIN_ADD_SPY = "admin_add_spy"
        ADMIN_CREATE_POLL = "admin_create_poll"
        ADMIN_ANSWER_TICKET = "admin_answer_ticket"
        REQUEST_LOAN = "request_loan"
        DAILY_SALE = "daily_sale_amount"
        SEARCH_ALLIANCE = "search_alliance"
        PHONEBOOK_SEARCH = "admin_phonebook_search"
        ALLIANCE_RENAME = "admin_ally_rename_name"
        ALLIANCE_CHLEADER = "admin_ally_chleader_name"
        ADMIN_LOGOUT = "admin_logout"
        BANK_QARD_GIVE_TARGET = "bank_qard_give_target"
        BANK_QARD_GIVE_AMOUNT = "bank_qard_give_amount"
        BANK_QARD_GIVE_DAYS = "bank_qard_give_days"
        BANK_QARD_TAKE_TARGET = "bank_qard_take_target"
        BANK_QARD_TAKE_AMOUNT = "bank_qard_take_amount"
        BANK_QARD_TAKE_DAYS = "bank_qard_take_days"
        PROMO_CODE_CREATE = "promo_code_create"

    # ==================== کش لیدربورد ====================
    _leaderboard_cache = {}
    _leaderboard_cache_time = 0
    
    def get_cached_leaderboard(self, rank_type="power"):
        now = time.time()
        if now - self._leaderboard_cache_time < 300:
            return self._leaderboard_cache.get(rank_type)
        self._leaderboard_cache = self._calculate_all_leaderboards()
        self._leaderboard_cache_time = now
        return self._leaderboard_cache.get(rank_type)
    
    def _calculate_all_leaderboards(self):
        result = {}
        players = [(pid, p) for pid, p in game_state["players"].items() if pid not in game_state.get("banned_kingdoms", [])]
        
        power_list = [(p["kingdom_name"], calculate_power(p) + calculate_defense_power(p)[0], get_player_rank(pid)) for pid, p in players]
        power_list.sort(key=lambda x: x[1], reverse=True)
        result["power"] = power_list[:10]
        
        rep_list = [(p["kingdom_name"], p.get("reputation", 0), get_player_rank(pid)) for pid, p in players]
        rep_list.sort(key=lambda x: x[1], reverse=True)
        result["reputation"] = rep_list[:10]
        
        wealth_list = [(p["kingdom_name"], p.get("gold", 0) + p.get("food", 0), get_player_rank(pid)) for pid, p in players]
        wealth_list.sort(key=lambda x: x[1], reverse=True)
        result["wealth"] = wealth_list[:10]
        
        victory_list = [(p["kingdom_name"], p.get("battles_won", 0), get_player_rank(pid)) for pid, p in players]
        victory_list.sort(key=lambda x: x[1], reverse=True)
        result["victories"] = victory_list[:10]
        
        xp_list = [(p["kingdom_name"], game_state.get("player_rank_xp", {}).get(pid, 0), get_player_rank(pid)) for pid, p in players]
        xp_list.sort(key=lambda x: x[1], reverse=True)
        result["xp"] = xp_list[:10]
        
        rank_score_list = [(p["kingdom_name"], p.get("rank_score", 1000), get_player_rank(pid)) for pid, p in players]
        rank_score_list.sort(key=lambda x: x[1], reverse=True)
        result["rank"] = rank_score_list[:10]
        
        return result

    # ==================== کش دفترچه تلفن ====================
    def get_cached_phonebook(self):
        now = time.time()
        if now - game_state.get("phonebook_cache_time", 0) < 300:
            return game_state.get("phonebook_cache", {})
        
        players = [(pid, p) for pid, p in game_state["players"].items() if pid not in game_state.get("banned_kingdoms", [])]
        players.sort(key=lambda x: x[1]["kingdom_name"].lower())
        
        cache = {"players": players, "total": len(players)}
        game_state["phonebook_cache"] = cache
        game_state["phonebook_cache_time"] = now
        save_data()
        return cache

    # ==================== پنل مدیریت با نشست ====================
    def menu_admin(self, user_id):
        if user_id != ADMIN_ID:
            return None
        if game_state.get("admin_session", {}).get(str(user_id), False):
            return self.admin_panel(user_id)
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_PASSWORD, "cancelable": True}
        save_data()
        self.send_message(user_id, "🔐 *ورود به پنل مدیریت*\n\nلطفاً رمز عبور را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
        return None

    def admin_logout(self, user_id):
        if user_id != ADMIN_ID:
            return
        game_state.setdefault("admin_session", {}).pop(str(user_id), None)
        save_data()
        self.send_message(user_id, "✅ شما از پنل مدیریت خارج شدید. برای ورود دوباره نیاز به رمز دارید.")

    def admin_panel(self, user_id):
        war_status = "⚔️ روشن" if game_state.get("war_enabled", True) else "🕊️ خاموش"
        pending_loans = len([l for l in game_state.get("loan_requests", []) if not l.get("processed", False)])
        pending_tickets = len([t for t in game_state.get("tickets", []) if t["status"] == "open"])
        pending_qard = len([r for r in game_state.get("qard_requests", []) if r.get("status") == "pending"])
        promo = game_state.get("active_promo")
        promo_text = f"🔖 {promo['code']} | {promo['discount']}٪ | {promo['used_count']}/{promo['max_uses']}" if promo else "بدون کد فعال"
        total_attacks_today = sum(game_state.get("daily_attacks", {}).values())
        
        rated_tickets = [t for t in game_state.get("tickets", []) if t.get("rating")]
        total_rating = sum(t.get("rating", 0) for t in rated_tickets)
        avg_rating = total_rating / len(rated_tickets) if rated_tickets else 0
        rating_counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        for t in rated_tickets:
            rating_counts[t.get("rating", 0)] += 1
        
        active_players = []
        for pid, p in game_state["players"].items():
            attacks = game_state.get("daily_attacks", {}).get(pid, 0)
            if attacks > 0:
                active_players.append((p["kingdom_name"], attacks))
        active_players.sort(key=lambda x: x[1], reverse=True)
        top_players = "\n".join([f"• {name}: {attacks} حمله" for name, attacks in active_players[:5]]) if active_players else "هیچکدام"
        
        txt = f"👑 *پنل فرماندهی کل*\n⚔️ وضعیت جنگ: {war_status}\n🏦 وام‌های در انتظار: {pending_loans}\n📈 درخواست قرض: {pending_qard}\n🎫 تیکت‌های باز: {pending_tickets}\n🏷️ کد تخفیف فعال: {promo_text}\n⚔️ کل حملات امروز: {total_attacks_today}\n━━━━━━━━━━━━━━━━\n"
        txt += f"🔥 *فعال‌ترین بازیکنان امروز:*\n{top_players}\n━━━━━━━━━━━━━━━━\n"
        txt += f"📊 *گزارش امتیازات تیکت:*\n"
        txt += f"⭐ میانگین امتیاز: {avg_rating:.1f}/5\n"
        txt += f"⭐⭐⭐⭐⭐ 5 ستاره: {rating_counts[5]} تیکت\n"
        txt += f"⭐⭐⭐⭐ 4 ستاره: {rating_counts[4]} تیکت\n"
        txt += f"⭐⭐⭐ 3 ستاره: {rating_counts[3]} تیکت\n"
        txt += f"⭐⭐ 2 ستاره: {rating_counts[2]} تیکت\n"
        txt += f"⭐ 1 ستاره: {rating_counts[1]} تیکت\n"
        
        kb = [
            [{"text": "📊 آمار کلی", "callback_data": "admin_stats"}, {"text": "🔄 ریست هفتگی", "callback_data": "admin_reset_weekly"}],
            [{"text": "⚔️ تغییر وضعیت جنگ", "callback_data": "admin_toggle_war"}, {"text": "🌐 پیام همگانی", "callback_data": "admin_broadcast"}],
            [{"text": "📞 دفترچه تلفن", "callback_data": "admin_phonebook"}, {"text": "🔄 ریست حملات", "callback_data": "admin_reset_attacks"}],
            [{"text": "🏦 مدیریت وام‌ها ▶️", "callback_data": "admin_loans_panel"}],
            [{"text": "📈 مدیریت قرض‌الحسنه ▶️", "callback_data": "admin_qard_panel"}],
            [{"text": "🏷️ مدیریت کد تخفیف", "callback_data": "admin_promo_panel"}],
            [{"text": "🎫 مدیریت تیکت‌ها ▶️", "callback_data": "admin_tickets_panel"}],
            [{"text": "📊 مدیریت نظرسنجی ▶️", "callback_data": "admin_polls_panel"}],
            [{"text": "🏪 تنظیم حراجی", "callback_data": "admin_sale_panel"}],
            [{"text": "👥 مدیریت بازیکنان ▶️", "callback_data": "admin_players_panel"}],
            [{"text": "🏰 مدیریت اتحادها ▶️", "callback_data": "admin_alliances_panel"}],
            [{"text": "📰 مدیریت اخبار ▶️", "callback_data": "admin_news_panel"}],
            [{"text": "🚪 خروج از پنل", "callback_data": "admin_logout"}, {"text": "🔙 بازگشت", "callback_data": "back_main"}]
        ]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def admin_promo_panel(self, user_id):
        if user_id != ADMIN_ID:
            return
        promo = game_state.get("active_promo")
        if promo:
            remaining = promo["max_uses"] - promo["used_count"]
            expire_str = datetime.fromtimestamp(promo["expire_time"]).strftime('%Y/%m/%d %H:%M')
            txt = f"🏷️ *کد تخفیف فعال*\n━━━━━━━━━━━━━━━━\n🔖 کد: `{promo['code']}`\n💸 تخفیف: {promo['discount']}٪\n👥 استفاده شده: {promo['used_count']}/{promo['max_uses']}\n⏳ باقی مانده: {remaining} نفر\n📅 انقضا: {expire_str}"
        else:
            txt = "🏷️ *مدیریت کد تخفیف*\n━━━━━━━━━━━━━━━━\n❌ هیچ کد تخفیف فعالی وجود ندارد."
        kb = [[{"text": "➕ ساخت کد تخفیف جدید", "callback_data": "admin_create_promo"}]]
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_admin"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_qard_panel(self, user_id):
        if user_id != ADMIN_ID:
            return
        requests = [r for r in game_state.get("qard_requests", []) if r.get("status") == "pending"]
        if not requests:
            self.send_message(user_id, "📭 هیچ درخواست قرض‌الحسنه‌ای در انتظار نیست.")
            return
        txt = "📈 *درخواست‌های قرض‌الحسنه*\n━━━━━━━━━━━━━━━━\n"
        kb = []
        for req in requests:
            lender = game_state["players"].get(req["lender_id"], {})
            borrower = game_state["players"].get(req["borrower_id"], {})
            txt += f"👤 وام‌دهنده: {lender.get('kingdom_name', '?')}\n"
            txt += f"👤 وام‌گیرنده: {borrower.get('kingdom_name', '?')}\n"
            txt += f"💰 مبلغ: {req['amount']:,} طلا\n"
            txt += f"📅 مدت: {req['days']} روز\n"
            txt += f"💸 کارمزد: {req['fee']} طلا\n🆔 {req['id']}\n\n"
            kb.append([{"text": f"✅ تأیید {lender.get('kingdom_name', '?')} → {borrower.get('kingdom_name', '?')}", "callback_data": f"admin_approve_qard_{req['id']}"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_admin"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    @require_admin
    def admin_stats(self, user_id):
        total_players = len(game_state["players"])
        total_gold = sum(p["gold"] for p in game_state["players"].values())
        total_power = sum(calculate_power(p) for p in game_state["players"].values())
        total_attacks_today = sum(game_state.get("daily_attacks", {}).values())
        txt = f"📊 *آمار کلی*\n👥 پایگاه‌ها: {total_players}\n💰 کل طلا: {total_gold:,}\n⚔️ کل قدرت: {total_power:,}\n🏰 اتحادها: {len(game_state.get('alliances', {}))}\n⚔️ نبردها: {len(game_state.get('battles', []))}\n⚔️ حملات امروز: {total_attacks_today}"
        self.send_message(user_id, txt)
        return True

    @require_admin
    def admin_reset_weekly(self, user_id):
        game_state["last_tax_collection"] = {}
        for p in game_state["players"].values():
            p["last_harvest_time"] = 0
        save_data()
        self.send_message(user_id, "✅ ریست هفتگی انجام شد")
        return True

    @require_admin
    def admin_toggle_war(self, user_id):
        game_state["war_enabled"] = not game_state.get("war_enabled", True)
        save_data()
        self.send_message(user_id, f"جنگ {'روشن' if game_state['war_enabled'] else 'خاموش'} شد")
        return True

    @require_admin
    def admin_reset_attacks(self, user_id):
        game_state["daily_attacks"] = {}
        game_state["attack_history"] = {}
        game_state["defense_history"] = {}
        game_state["defense_protection"] = {}
        game_state["last_attack_reset_date"] = date.today().isoformat()
        save_data()
        self.send_message(user_id, "✅ حملات و محافظت ریست شد.")
        return True

    @require_admin
    def admin_give_gold(self, user_id):
        for p in game_state["players"].values():
            p["gold"] += 500
        save_data()
        self.send_message(user_id, "✅ ۵۰۰ طلا به همه داده شد")
        return True

    @require_admin
    def admin_give_all(self, user_id):
        for p in game_state["players"].values():
            p["gold"] += 1000
            p["food"] += 2000
        save_data()
        self.send_message(user_id, "✅ پاداش همگانی داده شد")
        return True

    # ==================== منوهای اصلی ====================
    def menu_alliance(self, user_id):
        aid, ally = get_player_alliance(user_id)
        if not ally:
            return {"text": "🏰 شما عضو هیچ اتحادی نیستید.", "reply_markup": {"inline_keyboard": [
                [{"text": "🏰 ایجاد اتحاد", "callback_data": "create_alliance"}],
                [{"text": "🔍 جستجوی اتحاد", "callback_data": "search_alliance"}],
                [{"text": "🔙 بازگشت", "callback_data": "back_main"}
            ]]}}
        
        role = ally.get("member_roles", {}).get(str(user_id), "member")
        role_info = ALLIANCE_ROLES.get(role, ALLIANCE_ROLES["member"])
        total_power = sum(calculate_power(game_state["players"][m]) for m in ally["members"] if m in game_state["players"])
        
        txt = (f"🏰 *{ally['name']}* {ally.get('emblem','🏰')}\n"
               f"📝 {ally.get('description','بدون شرح')}\n"
               f"👥 اعضا: {len(ally['members'])}\n"
               f"⚔️ قدرت کل: {total_power:,}\n"
               f"💰 خزانه طلا: {ally.get('treasury_gold',0):,}\n"
               f"🌾 خزانه غذا: {ally.get('treasury_food',0):,}\n"
               f"🎖️ نقش شما: {role}\n"
               f"📅 تأسیس: {datetime.fromtimestamp(ally['created_at']).strftime('%Y/%m/%d')}")
        
        kb = [[{"text": "👥 لیست اعضا", "callback_data": f"alliance_members_{aid}"}]]
        
        if role_info["can_treasury"]:
            kb.append([{"text": "💰 واریز طلا", "callback_data": f"alliance_deposit_gold_{aid}"}, 
                       {"text": "🌾 واریز غذا", "callback_data": f"alliance_deposit_food_{aid}"}])
        
        if role_info["can_invite"]:
            kb.append([{"text": "📨 دعوت بازیکن", "callback_data": f"alliance_invite_{aid}"}])
        
        if role_info["can_war"]:
            kb.append([{"text": "⚔️ اعلان جنگ", "callback_data": f"alliance_war_{aid}"}])
        
        if role_info["can_manage_roles"] or ally["leader_id"] == str(user_id):
            kb.append([{"text": "🎖️ مدیریت نقش‌ها", "callback_data": f"alliance_roles_{aid}"}])
        
        if ally["leader_id"] == str(user_id):
            kb.append([{"text": "📝 شرح", "callback_data": f"alliance_description_{aid}"}, 
                       {"text": "🏳️ نشان", "callback_data": f"alliance_emblem_{aid}"},
                       {"text": "📋 درخواست‌ها", "callback_data": f"alliance_requests_{aid}"},
                       {"text": "📜 لاگ فعالیت", "callback_data": f"alliance_logs_{aid}"}])
        
        kb.append([{"text": "💬 چت اتحاد", "callback_data": f"alliance_chat_{aid}"}])
        kb.append([{"text": "🚪 ترک اتحاد", "callback_data": f"alliance_leave_{aid}"}, 
                   {"text": "🔙 بازگشت", "callback_data": "back_main"}])
        
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def alliance_members_menu(self, user_id, aid):
        if aid not in game_state["alliances"]:
            return self.menu_alliance(user_id)
        ally = game_state["alliances"][aid]
        txt = "👥 *لیست اعضا*\n"
        for m in ally["members"]:
            if m in game_state["players"]:
                p = game_state["players"][m]
                role = ally.get("member_roles", {}).get(m, "member")
                role_emoji = {"leader": "👑", "co_leader": "⭐", "general": "🎖️", "treasurer": "💰", "spy": "🕵️", "member": "👤"}
                emoji = role_emoji.get(role, "👤")
                txt += f"{emoji} {p['kingdom_name']} ({role}) - قدرت {calculate_power(p):,}\n"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": f"alliance_back_{aid}"}]]}}

    def alliance_chat_menu(self, user_id, aid):
        if aid not in game_state["alliances"]:
            return self.menu_alliance(user_id)
        ally = game_state["alliances"][aid]
        if str(user_id) not in ally["members"]:
            return self.menu_alliance(user_id)
        chat_messages = game_state.get("alliance_chats", {}).get(aid, [])
        chat_messages = chat_messages[-20:]
        txt = f"💬 *چت داخلی اتحاد {ally['name']}*\n━━━━━━━━━━━━━━━━\n"
        for msg in chat_messages:
            sender = game_state["players"].get(msg["user_id"], {}).get("kingdom_name", "?")
            txt += f"👤 {sender}: {msg['message']}\n"
        txt += f"\n📝 پیام خود را با فرمت زیر ارسال کنید:\n/message متن پیام"
        kb = [[{"text": "🔙 بازگشت", "callback_data": f"alliance_back_{aid}"}]]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def alliance_logs_menu(self, user_id, aid):
        if aid not in game_state["alliances"]:
            return self.menu_alliance(user_id)
        ally = game_state["alliances"][aid]
        if ally["leader_id"] != str(user_id):
            self.send_message(user_id, "❌ فقط رهبر اتحاد می‌تواند لاگ را ببیند.")
            return
        logs = game_state.get("alliance_logs", {}).get(aid, [])
        logs.reverse()
        if not logs:
            self.send_message(user_id, "📜 هیچ فعالیتی ثبت نشده است.")
            return
        txt = f"📜 *لاگ فعالیت اتحاد {ally['name']}*\n━━━━━━━━━━━━━━━━\n"
        for log in logs[:30]:
            player = game_state["players"].get(log["user_id"], {}).get("kingdom_name", "?")
            time_str = datetime.fromtimestamp(log["time"]).strftime("%H:%M %Y/%m/%d")
            action_text = {
                "join": f"👤 {player} به اتحاد پیوست",
                "leave": f"🚪 {player} اتحاد را ترک کرد",
                "deposit_gold": f"💰 {player} {log['details']} طلا واریز کرد",
                "deposit_food": f"🌾 {player} {log['details']} غذا واریز کرد",
                "war": f"⚔️ {player} اعلان جنگ داد: {log['details']}",
                "role_change": f"🎖️ {player} نقش {log['details']} را تغییر داد",
                "kick": f"🚫 {player} عضوی را اخراج کرد"
            }.get(log["action"], f"📌 {log['action']}: {log['details']}")
            txt += f"{action_text} - {time_str}\n"
        kb = [[{"text": "🔙 بازگشت", "callback_data": f"alliance_back_{aid}"}]]
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def alliance_logs(self, user_id, aid):
        if aid not in game_state["alliances"]:
            return
        ally = game_state["alliances"][aid]
        if ally["leader_id"] != str(user_id):
            return
        self.alliance_logs_menu(user_id, aid)

    # ==================== توابع کمکی اتحاد ====================
    def alliance_back(self, user_id, aid):
        if aid in game_state["alliances"]:
            ally = game_state["alliances"][aid]
            if str(user_id) in ally["members"]:
                return self.menu_alliance(user_id)
        return self.menu_alliance(user_id)

    def alliance_deposit_gold_amount(self, user_id, aid, amount):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if str(user_id) not in ally["members"]:
            self.send_message(user_id, "❌ شما عضو این اتحاد نیستید.")
            return
        p = game_state["players"][str(user_id)]
        if p["gold"] < amount:
            self.send_message(user_id, "❌ طلا کافی نیست.")
            return
        if amount <= 0:
            self.send_message(user_id, "❌ مقدار باید بیشتر از صفر باشد.")
            return
        p["gold"] -= amount
        ally["treasury_gold"] = ally.get("treasury_gold", 0) + amount
        add_alliance_log(aid, "deposit_gold", str(user_id), str(amount))
        save_data()
        self.send_message(user_id, f"✅ {amount} طلا به خزانه اتحاد واریز شد.")

    def alliance_deposit_food_amount(self, user_id, aid, amount):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if str(user_id) not in ally["members"]:
            self.send_message(user_id, "❌ شما عضو این اتحاد نیستید.")
            return
        p = game_state["players"][str(user_id)]
        if p["food"] < amount:
            self.send_message(user_id, "❌ غذا کافی نیست.")
            return
        if amount <= 0:
            self.send_message(user_id, "❌ مقدار باید بیشتر از صفر باشد.")
            return
        p["food"] -= amount
        ally["treasury_food"] = ally.get("treasury_food", 0) + amount
        add_alliance_log(aid, "deposit_food", str(user_id), str(amount))
        save_data()
        self.send_message(user_id, f"✅ {amount} غذا به خزانه اتحاد واریز شد.")

    def alliance_invite_send(self, user_id, aid, target_name):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if str(user_id) not in ally["members"]:
            self.send_message(user_id, "❌ شما عضو این اتحاد نیستید.")
            return
        role = ally.get("member_roles", {}).get(str(user_id), "member")
        if not ALLIANCE_ROLES.get(role, {}).get("can_invite", False):
            self.send_message(user_id, "❌ شما دسترسی دعوت ندارید.")
            return
        target_id = None
        for pid, p in game_state["players"].items():
            if p["kingdom_name"].lower() == target_name.lower():
                target_id = pid
                break
        if not target_id:
            self.send_message(user_id, "❌ بازیکن یافت نشد.")
            return
        if target_id == str(user_id):
            self.send_message(user_id, "❌ نمی‌توانید خودتان را دعوت کنید.")
            return
        if target_id in ally["members"]:
            self.send_message(user_id, "❌ این بازیکن قبلاً عضو اتحاد است.")
            return
        if target_id in ally.get("pending_requests", []):
            self.send_message(user_id, "❌ این بازیکن قبلاً درخواست عضویت داده است.")
            return
        ally.setdefault("pending_requests", []).append(target_id)
        save_data()
        safe_send(int(target_id), f"📨 شما توسط {game_state['players'][str(user_id)]['kingdom_name']} به اتحاد {ally['name']} دعوت شده‌اید.\nبرای قبول دعوت به بخش جستجوی اتحاد بروید.")
        self.send_message(user_id, f"✅ دعوتنامه برای {game_state['players'][target_id]['kingdom_name']} ارسال شد.")

    def alliance_war_declare(self, user_id, aid, target_name):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if str(user_id) not in ally["members"]:
            self.send_message(user_id, "❌ شما عضو این اتحاد نیستید.")
            return
        role = ally.get("member_roles", {}).get(str(user_id), "member")
        if not ALLIANCE_ROLES.get(role, {}).get("can_war", False):
            self.send_message(user_id, "❌ شما دسترسی اعلان جنگ ندارید.")
            return
        
        target_aid = None
        target_ally = None
        for t_aid, t_ally in game_state["alliances"].items():
            if t_ally["name"].lower() == target_name.lower():
                target_aid = t_aid
                target_ally = t_ally
                break
        
        if not target_ally:
            for pid, p in game_state["players"].items():
                if p["kingdom_name"].lower() == target_name.lower():
                    self.send_message(user_id, "⚠️ جنگ فقط بین اتحادها امکان‌پذیر است. ابتدا یک اتحاد بسازید.")
                    return
        
        if not target_ally:
            self.send_message(user_id, "❌ اتحاد هدف یافت نشد.")
            return
        
        if target_aid == aid:
            self.send_message(user_id, "❌ نمی‌توانید به اتحاد خودتان اعلان جنگ دهید.")
            return
        
        war_id = f"{aid}_{target_aid}_{int(time.time())}"
        game_state["active_wars"][war_id] = {
            "attacker": aid,
            "defender": target_aid,
            "start": time.time(),
            "duration": 86400,
            "attacker_name": ally["name"],
            "defender_name": target_ally["name"]
        }
        add_alliance_log(aid, "war", str(user_id), target_ally["name"])
        save_data()
        
        for m in ally["members"]:
            safe_send(int(m), f"⚔️ اتحاد {ally['name']} به اتحاد {target_ally['name']} اعلان جنگ داد!")
        for m in target_ally["members"]:
            safe_send(int(m), f"⚠️ اتحاد {ally['name']} به اتحاد {target_ally['name']} اعلان جنگ داد! آماده دفاع باشید!")
        
        self.send_message(user_id, f"✅ جنگ بین {ally['name']} و {target_ally['name']} آغاز شد!")

    def alliance_roles_change(self, user_id, aid, target_name, new_role):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if ally["leader_id"] != str(user_id):
            self.send_message(user_id, "❌ فقط رهبر اتحاد می‌تواند نقش‌ها را مدیریت کند.")
            return
        if new_role not in ALLIANCE_ROLES:
            self.send_message(user_id, "❌ نقش نامعتبر. نقش‌های قابل انتخاب: leader, co_leader, general, treasurer, spy, member")
            return
        
        target_id = None
        for pid, p in game_state["players"].items():
            if p["kingdom_name"].lower() == target_name.lower():
                target_id = pid
                break
        if not target_id:
            self.send_message(user_id, "❌ بازیکن یافت نشد.")
            return
        if target_id not in ally["members"]:
            self.send_message(user_id, "❌ این بازیکن عضو اتحاد نیست.")
            return
        
        old_role = ally["member_roles"].get(target_id, "member")
        if new_role == "leader":
            old_leader = ally["leader_id"]
            ally["leader_id"] = target_id
            ally["member_roles"][old_leader] = "co_leader"
        
        ally["member_roles"][target_id] = new_role
        add_alliance_log(aid, "role_change", str(user_id), f"{target_name} از {old_role} به {new_role}")
        save_data()
        
        safe_send(int(target_id), f"🎖️ نقش شما در اتحاد {ally['name']} به {new_role} تغییر یافت.")
        self.send_message(user_id, f"✅ نقش {game_state['players'][target_id]['kingdom_name']} به {new_role} تغییر یافت.")

    def alliance_description_change(self, user_id, aid, description):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if ally["leader_id"] != str(user_id):
            self.send_message(user_id, "❌ فقط رهبر اتحاد می‌تواند شرح را تغییر دهد.")
            return
        ally["description"] = description[:200]
        save_data()
        self.send_message(user_id, f"✅ شرح اتحاد به:\n{description[:200]} تغییر یافت.")

    def alliance_emblem_change(self, user_id, aid, emblem):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if ally["leader_id"] != str(user_id):
            self.send_message(user_id, "❌ فقط رهبر اتحاد می‌تواند نشان را تغییر دهد.")
            return
        if len(emblem) > 5:
            emblem = emblem[:2]
        ally["emblem"] = emblem
        save_data()
        self.send_message(user_id, f"✅ نشان اتحاد به {emblem} تغییر یافت.")

    def alliance_leave(self, user_id, aid):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if str(user_id) not in ally["members"]:
            self.send_message(user_id, "❌ شما عضو این اتحاد نیستید.")
            return
        if ally["leader_id"] == str(user_id) and len(ally["members"]) > 1:
            self.send_message(user_id, "❌ شما رهبر اتحاد هستید. ابتدا رهبری را به فرد دیگری واگذار کنید.")
            return
        ally["members"].remove(str(user_id))
        if str(user_id) in ally.get("member_roles", {}):
            del ally["member_roles"][str(user_id)]
        if len(ally["members"]) == 0:
            del game_state["alliances"][aid]
        else:
            add_alliance_log(aid, "leave", str(user_id), "")
        save_data()
        self.send_message(user_id, "🚪 شما از اتحاد خارج شدید.")

    def search_alliance(self, user_id):
        alliances = list(game_state.get("alliances", {}).items())
        if not alliances:
            self.send_message(user_id, "🏰 هیچ اتحادی وجود ندارد.")
            return
        
        total = len(alliances)
        pages = max(1, math.ceil(total / ALLIANCES_PER_PAGE))
        page = 0
        page_alliances = alliances[page * ALLIANCES_PER_PAGE:(page + 1) * ALLIANCES_PER_PAGE]
        
        txt = f"🔍 *لیست اتحادها* (صفحه {page + 1}/{pages})\n━━━━━━━━━━━━━━━━\n"
        kb = []
        for aid, ally in page_alliances:
            leader_name = game_state['players'].get(ally['leader_id'], {}).get('kingdom_name', '?')
            txt += f"{ally.get('emblem', '🏰')} *{ally['name']}*\n👥 {len(ally['members'])} عضو | 👑 {leader_name}\n"
            txt += f"📝 {ally.get('description', 'بدون شرح')[:50]}\n\n"
            kb.append([{"text": f"📨 درخواست عضویت به {ally['name']}", "callback_data": f"alliance_join_{aid}"}])
        
        nav = []
        if page > 0:
            nav.append({"text": "⬅️ قبلی", "callback_data": f"alliance_search_page_{page - 1}"})
        if page < pages - 1:
            nav.append({"text": "بعدی ➡️", "callback_data": f"alliance_search_page_{page + 1}"})
        if nav:
            kb.append(nav)
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_alliance"}])
        
        game_state["alliance_search_page"] = {"user_id": str(user_id), "page": page, "total": total, "pages": pages}
        save_data()
        
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def alliance_search_page(self, user_id, page):
        alliances = list(game_state.get("alliances", {}).items())
        if not alliances:
            self.send_message(user_id, "🏰 هیچ اتحادی وجود ندارد.")
            return
        
        total = len(alliances)
        pages = max(1, math.ceil(total / ALLIANCES_PER_PAGE))
        page = max(0, min(page, pages - 1))
        page_alliances = alliances[page * ALLIANCES_PER_PAGE:(page + 1) * ALLIANCES_PER_PAGE]
        
        txt = f"🔍 *لیست اتحادها* (صفحه {page + 1}/{pages})\n━━━━━━━━━━━━━━━━\n"
        kb = []
        for aid, ally in page_alliances:
            leader_name = game_state['players'].get(ally['leader_id'], {}).get('kingdom_name', '?')
            txt += f"{ally.get('emblem', '🏰')} *{ally['name']}*\n👥 {len(ally['members'])} عضو | 👑 {leader_name}\n"
            txt += f"📝 {ally.get('description', 'بدون شرح')[:50]}\n\n"
            kb.append([{"text": f"📨 درخواست عضویت به {ally['name']}", "callback_data": f"alliance_join_{aid}"}])
        
        nav = []
        if page > 0:
            nav.append({"text": "⬅️ قبلی", "callback_data": f"alliance_search_page_{page - 1}"})
        if page < pages - 1:
            nav.append({"text": "بعدی ➡️", "callback_data": f"alliance_search_page_{page + 1}"})
        if nav:
            kb.append(nav)
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_alliance"}])
        
        game_state["alliance_search_page"] = {"user_id": str(user_id), "page": page, "total": total, "pages": pages}
        save_data()
        
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def alliance_join(self, user_id, aid):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if str(user_id) in ally["members"]:
            self.send_message(user_id, "❌ شما قبلاً عضو این اتحاد هستید.")
            return
        if str(user_id) in ally.get("pending_requests", []):
            self.send_message(user_id, "❌ درخواست عضویت شما قبلاً ثبت شده است.")
            return
        ally.setdefault("pending_requests", []).append(str(user_id))
        add_alliance_log(aid, "join_request", str(user_id), "")
        save_data()
        
        leader_id = int(ally["leader_id"])
        leader_name = game_state['players'].get(ally["leader_id"], {}).get('kingdom_name', 'رهبر')
        player_name = game_state['players'].get(str(user_id), {}).get('kingdom_name', 'کاربر')
        safe_send(leader_id, f"📨 درخواست عضویت جدید در اتحاد {ally['name']}\n👤 از: {player_name}\n\nبرای مدیریت درخواست‌ها به پنل اتحاد بروید.")
        
        self.send_message(user_id, f"✅ درخواست عضویت شما به اتحاد {ally['name']} ارسال شد. منتظر تأیید {leader_name} باشید.")

    def alliance_requests_panel(self, user_id, aid):
        if aid not in game_state["alliances"]:
            self.send_message(user_id, "❌ اتحاد یافت نشد.")
            return
        ally = game_state["alliances"][aid]
        if ally["leader_id"] != str(user_id):
            self.send_message(user_id, "❌ فقط رهبر اتحاد می‌تواند درخواست‌ها را مدیریت کند.")
            return
        requests = ally.get("pending_requests", [])
        if not requests:
            self.send_message(user_id, "📭 هیچ درخواست عضویتی در انتظار نیست.")
            return
        txt = "📋 *درخواست‌های عضویت*\n\n"
        kb = []
        for req in requests:
            if req in game_state["players"]:
                p = game_state["players"][req]
                txt += f"👤 {p['kingdom_name']}\n"
                kb.append([{"text": f"✅ تأیید {p['kingdom_name']}", "callback_data": f"alliance_approve_{aid}_{req}"}])
                kb.append([{"text": f"❌ رد {p['kingdom_name']}", "callback_data": f"alliance_reject_{aid}_{req}"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": f"alliance_back_{aid}"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def alliance_approve_request(self, user_id, aid, target_id):
        if aid not in game_state["alliances"]:
            return
        ally = game_state["alliances"][aid]
        if ally["leader_id"] != str(user_id):
            return
        if target_id not in ally.get("pending_requests", []):
            return
        ally["pending_requests"].remove(target_id)
        ally["members"].append(target_id)
        ally.setdefault("member_roles", {})[target_id] = "member"
        add_alliance_log(aid, "join", target_id, "")
        save_data()
        safe_send(int(target_id), f"✅ درخواست عضویت شما در اتحاد {ally['name']} تأیید شد. به جمع ما خوش آمدی!")
        self.send_message(user_id, f"✅ {game_state['players'][target_id]['kingdom_name']} به اتحاد اضافه شد.")

    def alliance_reject_request(self, user_id, aid, target_id):
        if aid not in game_state["alliances"]:
            return
        ally = game_state["alliances"][aid]
        if ally["leader_id"] != str(user_id):
            return
        if target_id not in ally.get("pending_requests", []):
            return
        ally["pending_requests"].remove(target_id)
        save_data()
        safe_send(int(target_id), f"❌ درخواست عضویت شما در اتحاد {ally['name']} رد شد.")
        self.send_message(user_id, f"❌ درخواست {game_state['players'][target_id]['kingdom_name']} رد شد.")

    # ==================== منوهای اصلی ====================
    def menu_build(self, user_id):
        p = game_state["players"][str(user_id)]
        rep = p.get("reputation", 0)
        rank = get_player_rank(user_id)
        def get_price(building, base_price, current_count):
            return get_discounted_price(int(base_price * (1.2 ** current_count)), rep)
        
        gm_price = get_price("gold_mine", get_building_price(user_id, "gold_mine"), p.get("gold_mine", 0))
        or_price = get_price("oil_rig", get_building_price(user_id, "oil_rig"), p.get("oil_rig", 0))
        tp_price = get_price("trade_post", get_building_price(user_id, "trade_post"), p.get("trade_post", 0))
        
        maint_penalty = get_maintenance_penalty(user_id)
        maint_warning = "\n⚠️ *ساختمان‌ها نیاز به تعمیر دارن!*" if maint_penalty < 1.0 else ""
        txt = (f"🏗️ *ساختمان‌ها*{maint_warning}\n🪖 پناهگاه: {p.get('house',0)} (+۵۰ نفر)\n"
               f"🍞 جیره‌گاه: {p.get('farm',0)} (+۱۰۰ غذا/ساعت)\n"
               f"🏭 کارخانه اسلحه: {p.get('workshop',0)} (+۱۵ طلا/ساعت) {'🔒 نیاز به درجه ۲' if rank < 2 else ''}\n"
               f"🏥 بیمارستان صحرایی: {p.get('hospital',0)} (-۲۰٪ تلفات) {'🔒 نیاز به درجه ۴' if rank < 4 else ''}\n"
               f"🍻 باشگاه افسران: {p.get('tavern',0)} (+۱۰٪ درآمد) {'🔒 نیاز به درجه ۵' if rank < 5 else ''}\n"
               f"📦 انبار تسلیحات: {p.get('market',0)} (+۲۰ طلا/ساعت) {'🔒 نیاز به درجه ۶' if rank < 6 else ''}\n"
               f"🏛️ پادگان نظامی: {p.get('barracks',0)} (+۳۰ سقف) {'🔒 نیاز به درجه ۳' if rank < 3 else ''}\n"
               f"⛽ مخزن سوخت: {p.get('gold_mine',0)} (+۵۰ طلا/ساعت) | بعدی: {gm_price} طلا {'🔒 نیاز به درجه ۳' if rank < 3 else ''}\n"
               f"🛢️ پالایشگاه: {p.get('oil_rig',0)} (+۱۰۰ غذا/ساعت) | بعدی: {or_price} طلا {'🔒 نیاز به درجه ۵' if rank < 5 else ''}\n"
               f"🚢 بندر: {p.get('trade_post',0)} (+۳۰ طلا, +۳۰ غذا) | بعدی: {tp_price} طلا {'🔒 نیاز به درجه ۷' if rank < 7 else ''}\n"
               f"🍞 مصرف روزانه: {p['population'] * FOOD_PER_CITIZEN} غذا")
        kb = []
        if rank >= 1:
            kb.append([{"text": f"🪖 پناهگاه ({get_discounted_price(get_building_price(user_id, 'house'), rep)} طلا)", "callback_data": "bulk_build_house"},
                       {"text": f"🍞 جیره‌گاه ({get_discounted_price(get_building_price(user_id, 'farm'), rep)} طلا)", "callback_data": "bulk_build_farm"}])
        if rank >= 2:
            kb.append([{"text": f"🏭 کارخانه اسلحه ({get_discounted_price(get_building_price(user_id, 'workshop'), rep)} طلا)", "callback_data": "bulk_build_workshop"}])
        if rank >= 3:
            kb.append([{"text": f"🏛️ پادگان نظامی ({get_discounted_price(get_building_price(user_id, 'barracks'), rep)} طلا)", "callback_data": "bulk_build_barracks"},
                       {"text": f"⛽ مخزن سوخت ({gm_price} طلا)", "callback_data": "bulk_build_gold_mine"}])
        if rank >= 4:
            kb.append([{"text": f"🏥 بیمارستان صحرایی ({get_discounted_price(get_building_price(user_id, 'hospital'), rep)} طلا)", "callback_data": "bulk_build_hospital"}])
        if rank >= 5:
            kb.append([{"text": f"🍻 باشگاه افسران ({get_discounted_price(get_building_price(user_id, 'tavern'), rep)} طلا)", "callback_data": "bulk_build_tavern"},
                       {"text": f"🛢️ پالایشگاه ({or_price} طلا)", "callback_data": "bulk_build_oil_rig"}])
        if rank >= 6:
            kb.append([{"text": f"📦 انبار تسلیحات ({get_discounted_price(get_building_price(user_id, 'market'), rep)} طلا)", "callback_data": "bulk_build_market"}])
        if rank >= 7:
            kb.append([{"text": f"🚢 بندر ({tp_price} طلا)", "callback_data": "bulk_build_trade_post"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": "back_main"}])
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def menu_army(self, user_id):
        p = game_state["players"][str(user_id)]
        rep = p.get("reputation", 0)
        rank = get_player_rank(user_id)
        training_discount = 0
        if rank >= 2:
            training_discount = 5
        if rank >= 5:
            training_discount = 10
        if rank >= 11:
            training_discount = 15
        if rank >= 17:
            training_discount = 20
        barracks_limit = p.get("barracks", 0) * 30
        pop_limit = p["population"] // 100 * 5
        force_limit = barracks_limit + pop_limit
        total_force = sum(p.get(u, 0) for u in UNIT_POWER)
        limit_text = f"\n👥 سقف نیرو: {total_force}/{force_limit}" if force_limit > 0 else ""
        discount_text = f"\n🎖️ تخفیف درجه: {training_discount}٪" if training_discount > 0 else ""
        txt = (f"⚔️ *نیروهای مسلح*{limit_text}{discount_text}\n"
               f"🎖️ سرباز: {p['vikings']} (قدرت {UNIT_POWER['vikings']}) | 💰 {get_discounted_price(PRICES['vikings'], rep)} طلا | 🍞 {FOOD_TRAIN_COST['vikings']} غذا\n"
               f"🔫 کماندو: {p['knights']} (قدرت {UNIT_POWER['knights']}) | 💰 {get_discounted_price(PRICES['knights'], rep)} طلا | 🍞 {FOOD_TRAIN_COST['knights']} غذا\n"
               f"🎯 تک‌تیرانداز: {p['archers']} (قدرت {UNIT_POWER['archers']}) | 💰 {get_discounted_price(PRICES['archers'], rep)} طلا | 🍞 {FOOD_TRAIN_COST['archers']} غذا\n"
               f"💣 توپخانه: {p.get('catapult',0)} (قدرت {UNIT_POWER['catapult']}) | 💰 {get_discounted_price(PRICES['catapult'], rep)} طلا | 🍞 {FOOD_TRAIN_COST['catapult']} غذا\n"
               f"🛡️ تانک: {p.get('war_elephant',0)} (قدرت {UNIT_POWER['war_elephant']}) | 💰 {get_discounted_price(PRICES['war_elephant'], rep)} طلا | 🍞 {FOOD_TRAIN_COST['war_elephant']} غذا\n"
               f"💉 پزشک رزمی: {p.get('alchemist',0)} (قدرت {UNIT_POWER['alchemist']}) | 💰 {get_discounted_price(PRICES['alchemist'], rep)} طلا | 🍞 {FOOD_TRAIN_COST['alchemist']} غذا\n"
               f"🔸━━━━━━━━━━━━━━🔸\n⚔️ تجهیزات تهاجمی: 🔫{p.get('sword',0)} 🚀{p.get('lance',0)} 🔭{p.get('longbow',0)} 🏗️{p.get('siege_tower',0)} 📻{p.get('war_drum',0)}\n"
               f"🛡️ تجهیزات دفاعی: 🦺{p.get('shield',0)} 🥷{p.get('armor',0)} 🔗{p.get('wall',0)} 🗼{p.get('tower',0)} 💥{p.get('moat',0)}")
        kb = [
            [{"text": "🎖️ سرباز", "callback_data": "bulk_train_vikings"}, {"text": "🔫 کماندو", "callback_data": "bulk_train_knights"}],
            [{"text": "🎯 تک‌تیرانداز", "callback_data": "bulk_train_archers"}, {"text": "💣 توپخانه", "callback_data": "bulk_train_catapult"}],
            [{"text": "🛡️ تانک", "callback_data": "bulk_train_war_elephant"}, {"text": "💉 پزشک رزمی", "callback_data": "bulk_train_alchemist"}],
            [{"text": "⚔️ تجهیزات تهاجمی", "callback_data": "equipment_offensive"}, {"text": "🛡️ تجهیزات دفاعی", "callback_data": "equipment_defensive"}],
            [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
        ]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def equipment_offensive_menu(self, user_id):
        rep = game_state["players"][str(user_id)].get("reputation", 0)
        rank = get_player_rank(user_id)
        
        offensive_items = {
            "sword": {"name": "🔫 مسلسل", "price_key": "sword", "min_rank": 1},
            "lance": {"name": "🚀 موشک‌انداز", "price_key": "lance", "min_rank": 1},
            "longbow": {"name": "🔭 دراگونوف", "price_key": "longbow", "min_rank": 1},
            "siege_tower": {"name": "🏗️ لانچر موشک", "price_key": "siege_tower", "min_rank": 13},
            "war_drum": {"name": "📻 بیسیم", "price_key": "war_drum", "min_rank": 7}
        }
        
        kb = []
        for equip_id, data in offensive_items.items():
            if rank >= data["min_rank"]:
                price = get_discounted_price(PRICES.get(data["price_key"], 0), rep)
                btn_text = f"{data['name']} ({price} طلا)"
                kb.append([{"text": btn_text, "callback_data": f"bulk_buy_{equip_id}"}])
            else:
                kb.append([{"text": f"🔒 {data['name']} (نیاز به درجه {data['min_rank']})", "callback_data": "noop"}])
        
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_army"}])
        return {"text": "⚔️ *تجهیزات تهاجمی*", "reply_markup": {"inline_keyboard": kb}}

    def equipment_defensive_menu(self, user_id):
        rep = game_state["players"][str(user_id)].get("reputation", 0)
        return {"text": "🛡️ *تجهیزات دفاعی*", "reply_markup": {"inline_keyboard": [
            [{"text": f"🦺 جلیقه ضدگلوله ({get_discounted_price(PRICES['shield'], rep)} طلا)", "callback_data": "bulk_buy_shield"}],
            [{"text": f"🥷 لباس استتار ({get_discounted_price(PRICES['armor'], rep)} طلا)", "callback_data": "bulk_buy_armor"}],
            [{"text": f"🔗 سیم خاردار ({get_discounted_price(PRICES['wall'], rep)} طلا)", "callback_data": "bulk_buy_wall"}],
            [{"text": f"🗼 برج دیده‌بانی ({get_discounted_price(PRICES['tower'], rep)} طلا)", "callback_data": "bulk_buy_tower"}],
            [{"text": f"💥 میدان مین ({get_discounted_price(PRICES['moat'], rep)} طلا)", "callback_data": "bulk_buy_moat"}],
            [{"text": "🔙 بازگشت", "callback_data": "menu_army"}]
        ]}}

    def menu_battle(self, user_id):
        clean_expired_wars()
        reset_daily_attacks()
        if not game_state.get("war_enabled", True):
            return {"text": "🕊️ *جنگ غیرفعال است.*", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        in_war, war = is_player_in_war(user_id)
        if in_war:
            return {"text": f"🔥 در جنگ!\n⏳ {int(war['duration']-(time.time()-war['start']))} ثانیه", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        
        rank = get_player_rank(user_id)
        rank_bonus_attacks = 0
        if rank >= 3:
            rank_bonus_attacks += 1
        if rank >= 6:
            rank_bonus_attacks += 2
        if rank >= 9:
            rank_bonus_attacks += 3
        if rank >= 12:
            rank_bonus_attacks += 4
        if rank >= 15:
            rank_bonus_attacks += 5
        if rank >= 18:
            rank_bonus_attacks += 10
        max_attacks = MAX_ATTACKS_PER_DAY + rank_bonus_attacks
        daily_attacks = game_state.get("daily_attacks", {}).get(str(user_id), 0)
        if daily_attacks >= max_attacks:
            return {"text": f"⛔️ سقف حمله! {max_attacks} تا.", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        if is_newbie_protected(user_id):
            return {"text": f"🛡️ حفاظت شده! {NEWBIE_PROTECTION_HOURS} ساعت.", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        if is_defense_protected(user_id):
            return {"text": f"🛡️ *محافظت دفاعی!* {MAX_DEFENSES_BEFORE_PROTECTION} بار بهت حمله شده. {DEFENSE_PROTECTION_HOURS} ساعت محافظتی.", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        
        attacker_power = calculate_power(game_state["players"][str(user_id)]) + calculate_defense_power(game_state["players"][str(user_id)])[0]
        attack_history = game_state.get("attack_history", {}).get(str(user_id), [])
        recent_attacks = [a for a in attack_history if time.time() - a.get("time", 0) < 3600]
        
        players = []
        aid, _ = get_player_alliance(user_id)
        for pid, p in game_state["players"].items():
            if pid == str(user_id) or pid in game_state.get("banned_kingdoms", []) or is_newbie_protected(pid) or is_defense_protected(pid) or is_player_in_war(pid)[0]:
                continue
            recent_to_target = [a for a in recent_attacks if a.get("target") == pid]
            if len(recent_to_target) >= CHAIN_ATTACK_LIMIT:
                continue
            p_aid, _ = get_player_alliance(pid)
            if aid and p_aid == aid:
                continue
            defender_power = calculate_power(p) + calculate_defense_power(p)[0]
            if defender_power < attacker_power * MIN_POWER_RATIO:
                continue
            players.append((pid, p["kingdom_name"], defender_power))
        
        if not players:
            return {"text": "❌ هیچ هدفی در محدوده قدرت تو نیست.", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        
        txt = f"🔥 *میدان نبرد*\n⚔️ حملات امروز: {daily_attacks}/{max_attacks}\n⚖️ فقط اهداف بالای {int(attacker_power*MIN_POWER_RATIO):,} قدرت"
        kb = []
        for pid, name, def_power in players[:5]:
            chance = int((attacker_power / max(1, def_power)) * 50)
            chance = min(95, max(5, chance))
            kb.append([{"text": f"⚔️ {name} (شانس {chance}٪)", "callback_data": f"attack_select_{pid}"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": "back_main"}])
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def attack_select_menu(self, user_id, target_id):
        p = game_state["players"][str(user_id)]
        target = game_state["players"][target_id]
        
        att_power = calculate_power(p) + calculate_defense_power(p)[0]
        def_power = calculate_power(target) + calculate_defense_power(target)[0]
        chance = int((att_power / max(1, def_power)) * 50)
        chance = min(95, max(5, chance))
        
        txt = f"⚔️ *آماده حمله به {target['kingdom_name']}*\n📊 شانس پیروزی: {chance}٪\n\nچند نفر می‌فرستی؟"
        kb = []
        for unit in UNIT_POWER.keys():
            if p.get(unit, 0) > 0:
                kb.append([{"text": f"{ITEM_NAMES_FA.get(unit, unit)} (داری {p.get(unit,0)})", "callback_data": f"attack_set_{target_id}_{unit}"}])
        kb.append([{"text": "✅ تأیید و حمله", "callback_data": f"attack_confirm_{target_id}"}])
        kb.append([{"text": "🔙 انصراف", "callback_data": "back_main"}])
        game_state["waiting_for"][f"attack_{user_id}_{target_id}"] = {"cancelable": True}
        save_data()
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def execute_attack(self, attacker_id, defender_id, selected_units):
        try:
            att = game_state["players"][attacker_id]
            defe = game_state["players"][defender_id]
            
            att_units_before = {u: att.get(u, 0) for u in UNIT_POWER.keys()}
            def_units_before = {u: defe.get(u, 0) for u in UNIT_POWER.keys()}
            
            att_power = 0
            for u, c in selected_units.items():
                if u in UNIT_POWER and c:
                    base = UNIT_POWER[u] * c
                    if u == "vikings":
                        base *= (1 + 0.5 * att.get("sword", 0))
                    elif u == "knights":
                        base *= (1 + 0.5 * att.get("lance", 0))
                    elif u == "archers":
                        base *= (1 + 0.5 * att.get("longbow", 0))
                    elif u == "catapult":
                        base *= (1 + 0.8 * att.get("siege_tower", 0))
                    att_power += base
            att_power *= (1 + 0.2 * att.get("war_drum", 0))
            def_power, dmg_red = calculate_defense_power(defe)
            if defe.get("moat", 0):
                att_power = int(att_power * (1 - 0.3 * defe["moat"]))
            total = att_power + def_power
            if total == 0:
                return "draw", 0, 0, 0, 0
            att_chance = max(0.1, min(0.9, (att_power / total) * 0.7 + 0.15 + random.uniform(-0.1, 0.1)))
            winner = "attacker" if random.random() < att_chance else "defender"
            dmg_ratio = min(0.8, (def_power if winner == "attacker" else att_power) / max(1, att_power if winner == "attacker" else def_power))
            
            att_losses = {}
            def_losses = {}
            for u in UNIT_POWER:
                old_def = defe.get(u, 0)
                new_def = max(0, old_def - int(old_def * dmg_ratio * dmg_red))
                def_losses[u] = old_def - new_def
                defe[u] = new_def
                
                if u in selected_units:
                    old_att = att.get(u, 0)
                    new_att = max(0, old_att - int(selected_units[u] * dmg_ratio * 0.8))
                    att_losses[u] = old_att - new_att
                    att[u] = new_att
            
            gold_loot = food_loot = 0
            attacker_rank = get_player_rank(attacker_id)
            defender_rank = get_player_rank(defender_id)
            base_gold_loot = int(defe['gold'] * 0.15)
            base_food_loot = int(defe['food'] * 0.15)
            gold_loot = int(base_gold_loot)
            food_loot = int(base_food_loot)
            
            if winner == "attacker":
                att['gold'] += gold_loot
                att['food'] += food_loot
                defe['gold'] -= gold_loot
                defe['food'] -= food_loot
                att["battles_won"] = att.get("battles_won", 0) + 1
                add_xp(attacker_id, 50)
                add_xp(defender_id, 10)
                self.update_mission_progress(attacker_id, "battle", 1)
                self.update_mission_progress(attacker_id, "gold", gold_loot)
                self.send_notification(defender_id, "⚔️ حمله به پایگاه شما", f"بازیکن {att['kingdom_name']} به شما حمله کرد و {gold_loot} طلا و {food_loot} غذا غارت کرد.", "attack")
            else:
                defe["defenses_won"] = defe.get("defenses_won", 0) + 1
                add_xp(defender_id, 50)
                add_xp(attacker_id, 10)
                if game_state.get("insurance", {}).get(defender_id, 0) > time.time():
                    insurance_gold = int(gold_loot * INSURANCE_COVERAGE)
                    defe['gold'] += insurance_gold
                    safe_send(int(defender_id), f"🛡️ *بیمه!*\n💰 {insurance_gold} طلا از خسارت جنگ جبران شد.")
                self.send_notification(attacker_id, "💔 شکست در حمله", f"حمله شما به {defe['kingdom_name']} ناموفق بود و {gold_loot} طلا و {food_loot} غذا از دست دادید.", "attack")
            
            battle_report = {
                "attacker": att['kingdom_name'],
                "defender": defe['kingdom_name'],
                "winner": winner,
                "attacker_power": int(att_power),
                "defender_power": int(def_power),
                "gold_loot": gold_loot,
                "food_loot": food_loot,
                "attacker_losses": att_losses,
                "defender_losses": def_losses,
                "attacker_units_before": att_units_before,
                "defender_units_before": def_units_before,
                "time": time.time()
            }
            add_battle_report(attacker_id, battle_report)
            add_battle_report(defender_id, battle_report)
            
            game_state.setdefault("defense_history", {}).setdefault(defender_id, []).append(time.time())
            game_state.setdefault("daily_attacks", {})[attacker_id] = game_state.get("daily_attacks", {}).get(attacker_id, 0) + 1
            game_state.setdefault("attack_history", {}).setdefault(attacker_id, []).append({
                "target": defender_id,
                "time": time.time(),
                "result": winner
            })
            att["last_attack_time"] = time.time()
            att["total_gold_earned"] = att.get("total_gold_earned", 0) + gold_loot
            war_key = f"{min(attacker_id, defender_id)}_{max(attacker_id, defender_id)}"
            game_state["active_wars"][war_key] = {"attacker": attacker_id, "defender": defender_id, "start": time.time(), "duration": BATTLE_COOLDOWN}
            game_state["battles"].append({"id": str(int(time.time())), "attacker": attacker_id, "defender": defender_id, "winner": winner, "attacker_power": int(att_power), "defender_power": int(def_power), "gold_loot": gold_loot, "food_loot": food_loot, "time": time.time()})
            if len(game_state["battles"]) > 100:
                game_state["battles"] = game_state["battles"][-100:]
            if len(game_state["attack_history"][attacker_id]) > 50:
                game_state["attack_history"][attacker_id] = game_state["attack_history"][attacker_id][-50:]
            if winner != "draw":
                game_state["players"][attacker_id if winner == "attacker" else defender_id]["reputation"] = game_state["players"][attacker_id if winner == "attacker" else defender_id].get("reputation", 0) + 10
            log_activity(f"BATTLE: {attacker_id} vs {defender_id} | Winner: {winner} | Gold: {gold_loot}")
            check_achievements(attacker_id)
            check_achievements(defender_id)
            clear_power_cache(attacker_id)
            clear_power_cache(defender_id)
            save_data()
            
            report_text = self.format_battle_report(battle_report)
            safe_send(int(attacker_id), report_text)
            
            return winner, att_power, def_power, gold_loot, food_loot
        except Exception as e:
            log_error(f"execute_attack error: {e}")
            return "draw", 0, 0, 0, 0

    def format_battle_report(self, report):
        att_name = report['attacker']
        def_name = report['defender']
        winner = report['winner']
        winner_name = att_name if winner == "attacker" else def_name
        txt = f"📊 *گزارش نبرد*\n━━━━━━━━━━━━━━━━\n⚔️ {att_name} vs {def_name}\n🏆 برنده: {winner_name}\n━━━━━━━━━━━━━━━━\n"
        txt += f"🔻 *نیروهای {att_name}:*\n"
        for u in UNIT_POWER.keys():
            before = report['attacker_units_before'].get(u, 0)
            loss = report['attacker_losses'].get(u, 0)
            after = before - loss
            if before > 0 or loss > 0:
                txt += f"• {ITEM_NAMES_FA.get(u, u)}: {before} → {after} (🔻{loss})\n"
        txt += f"\n🔺 *نیروهای {def_name}:*\n"
        for u in UNIT_POWER.keys():
            before = report['defender_units_before'].get(u, 0)
            loss = report['defender_losses'].get(u, 0)
            after = before - loss
            if before > 0 or loss > 0:
                txt += f"• {ITEM_NAMES_FA.get(u, u)}: {before} → {after} (🔻{loss})\n"
        txt += f"\n💰 *غنائم:* {report['gold_loot']} طلا، {report['food_loot']} غذا\n"
        if winner == "attacker":
            txt += f"🎉 پیروزی! غنائم به خزانه اضافه شد."
        else:
            txt += f"💔 شکست! دفاع {def_name} موفق بود."
        return txt

    def menu_economy(self, user_id):
        p = game_state["players"][str(user_id)]
        tax_av = time.time() - game_state["last_tax_collection"].get(str(user_id), 0) >= 7 * 24 * 3600
        gold_inc, food_inc = calculate_income(p)
        last_harvest = p.get("last_harvest_time", 0)
        harvest_text = "✅ آماده" if time.time() - last_harvest >= HARVEST_COOLDOWN else f"⏳ {int((HARVEST_COOLDOWN-(time.time()-last_harvest))//60)} دقیقه"
        maint_penalty = get_maintenance_penalty(user_id)
        maint_warning = "\n⚠️ *ساختمان‌ها نیاز به تعمیر دارن!*" if maint_penalty < 1.0 else ""
        txt = (f"💰 *اقتصاد*{maint_warning}\nطلای موجود: {p['gold']:,}\nغذا: {p['food']:,}\n👥 جمعیت: {p['population']:,}\n"
               f"📈 درآمد خالص: +{gold_inc} طلا, +{food_inc} غذا\n🍞 مصرف روزانه: {p['population'] * FOOD_PER_CITIZEN} غذا\n"
               f"💸 انتقال: {game_state.get('daily_transfers', {}).get(str(user_id), 0)}/{MAX_TRANSFERS_PER_DAY}\n"
               f"🌾 برداشت: {harvest_text}\n💰 مالیات: {'✅' if tax_av else '⏳ هفته آینده'}")
        kb = [
            [{"text": "💰 مالیات", "callback_data": "collect_tax"}, {"text": "🌾 برداشت", "callback_data": "harvest"}],
            [{"text": "💳 فروشگاه", "callback_data": "menu_shop"}, {"text": "🌍 انتقال", "callback_data": "transfer_outside"}],
            [{"text": "🏦 بانک مرکزی", "callback_data": "bank_menu"}],
            [{"text": "🔧 تعمیر ساختمان‌ها", "callback_data": "maintenance_repair"}],
            [{"text": "🏪 حراجی امروز", "callback_data": "daily_sale_menu"}],
            [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
        ]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def menu_spy(self, user_id):
        players = [(pid, p["kingdom_name"]) for pid, p in game_state["players"].items() if pid != str(user_id) and pid not in game_state.get("banned_kingdoms", [])]
        if not players:
            return {"text": "❌ هیچ هدفی نیست.", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        kb = [[{"text": f"🕵️ {name}", "callback_data": f"spy_select_{pid}"}] for pid, name in players[:5]]
        kb.append([{"text": "🔙 بازگشت", "callback_data": "back_main"}])
        return {"text": "🕵️ *جاسوسی*\nهدف مورد نظر را انتخاب کنید:", "reply_markup": {"inline_keyboard": kb}}

    def get_spy_info(self, target_id):
        t = game_state["players"][target_id]
        sections = [("💰 طلا", f"{t['gold']:,}"), ("🌾 غذا", f"{t['food']:,}"), ("⚔️ قدرت", f"{calculate_power(t):,}"), ("🛡️ دفاع", f"{calculate_defense_power(t)[0]:,}"), ("👥 جمعیت", f"{t['population']:,}"), ("🎖️ سرباز", str(t['vikings'])), ("🔫 کماندو", str(t['knights']))]
        selected = random.sample(sections, random.randint(4, 6))
        return f"🕵️ *جاسوسی از {t['kingdom_name']}*\n" + "\n".join(f"{l}: {v}" for l, v in selected)

    def menu_rank(self, user_id):
        return {"text": "🏆 *رتبه‌بندی پیشرفته*\n\nدسته مورد نظر را انتخاب کنید:", "reply_markup": {"inline_keyboard": [
            [{"text": "⚔️ قدرت کلی", "callback_data": "rank_power"}],
            [{"text": "⭐ اعتبار (Reputation)", "callback_data": "rank_reputation"}],
            [{"text": "💰 ثروت (طلا + غذا)", "callback_data": "rank_wealth"}],
            [{"text": "🏆 پیروزی‌ها", "callback_data": "rank_victories"}],
            [{"text": "🎖️ درجه نظامی", "callback_data": "rank_xp"}],
            [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
        ]}}

    def rank_power_menu(self, user_id):
        cached = self.get_cached_leaderboard("power")
        if not cached:
            cached = []
        txt = "🏆 *برترین قدرت‌ها*\n"
        for i, (name, power, rank) in enumerate(cached[:10], 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            rank_data = COMMANDER_RANKS.get(rank, COMMANDER_RANKS[1])
            txt += f"{medal} {name} {rank_data['emoji']}\n   ⚔️ {power:,}\n"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_rank"}]]}}

    def rank_reputation_menu(self, user_id):
        cached = self.get_cached_leaderboard("reputation")
        if not cached:
            cached = []
        txt = "🏆 *برترین اعتبار*\n"
        for i, (name, rep, rank) in enumerate(cached[:10], 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            rank_data = COMMANDER_RANKS.get(rank, COMMANDER_RANKS[1])
            txt += f"{medal} {name} {rank_data['emoji']}\n   ⭐ {rep}\n"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_rank"}]]}}

    def rank_wealth_menu(self, user_id):
        cached = self.get_cached_leaderboard("wealth")
        if not cached:
            cached = []
        txt = "🏆 *ثروتمندترین فرماندهان*\n"
        for i, (name, wealth, rank) in enumerate(cached[:10], 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            rank_data = COMMANDER_RANKS.get(rank, COMMANDER_RANKS[1])
            txt += f"{medal} {name} {rank_data['emoji']}\n   💰 {wealth:,}\n"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_rank"}]]}}

    def rank_victories_menu(self, user_id):
        cached = self.get_cached_leaderboard("victories")
        if not cached:
            cached = []
        txt = "🏆 *پرافتخارترین فرماندهان*\n"
        for i, (name, wins, rank) in enumerate(cached[:10], 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            rank_data = COMMANDER_RANKS.get(rank, COMMANDER_RANKS[1])
            txt += f"{medal} {name} {rank_data['emoji']}\n   🏆 {wins}\n"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_rank"}]]}}

    def rank_xp_menu(self, user_id):
        cached = self.get_cached_leaderboard("xp")
        if not cached:
            cached = []
        txt = "🏆 *برترین درجات*\n"
        for i, (name, xp, rank) in enumerate(cached[:10], 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            rank_data = COMMANDER_RANKS.get(rank, COMMANDER_RANKS[1])
            txt += f"{medal} {name} {rank_data['emoji']} *{rank_data['name']}*\n   📊 {xp:,}\n"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_rank"}]]}}

    def menu_referral(self, user_id):
        ref = game_state["referrals"].get(str(user_id), {"count": 0, "bonus": 0})
        referral_count = ref["count"]
        pending_bonus = ref["bonus"]
        
        if referral_count < 10:
            remaining = 10 - referral_count
            next_reward = "۵,۰۰۰ طلا + عنوان «مبلغ»"
        elif referral_count < 50:
            remaining = 50 - referral_count
            next_reward = "۵۰,۰۰۰ طلا + عنوان «سفیر»"
        elif referral_count < 200:
            remaining = 200 - referral_count
            next_reward = "۲۰۰,۰۰۰ طلا + عنوان «افسانه»"
        else:
            remaining = 0
            next_reward = "به حداکثر رسیدی!"
        
        promo_text = f"⚔️ *به Apex Matrix بپیوند!*\n\n🎁 با لینک من ثبت‌نام کن و ۱۰,۰۰۰ طلا + ۵۰ اعتبار هدیه بگیر!\n🔗 https://ble.ir/ApexWorldBot?start={user_id}\n\n🔥 بازی استراتژیک با ۱۸ درجه نظامی، نبردهای حماسی، اتحاد و اقتصاد پیشرفته!"
        
        txt = f"🤝 *رفرال پیشرفته*\n━━━━━━━━━━━━━━━━\n\n"
        txt += f"🪖 فرمانده، دوستانت را به میدان نبرد دعوت کن!\n\n"
        txt += f"📋 *متن تبلیغاتی آماده (کپی کنید):*\n`{promo_text}`\n\n"
        txt += f"🔗 لینک دعوت اختصاصی تو:\n`https://ble.ir/ApexWorldBot?start={user_id}`\n\n"
        txt += f"━━━━━━━━━━━━━━━━\n"
        txt += f"👥 تعداد دعوت: {referral_count}\n"
        txt += f"💰 پاداش دریافتی: {pending_bonus:,} طلا\n"
        if remaining > 0:
            txt += f"📊 تا پاداش بعدی: {remaining} دعوت دیگر ({next_reward})\n"
        else:
            txt += f"🏆 شما به بالاترین سطح رسیدی!\n"
        txt += f"━━━━━━━━━━━━━━━━\n"
        txt += f"💡 هر دوست که با لینک تو بیاد، هم تو ۱۰,۰۰۰ طلا + ۵۰ اعتبار می‌گیری، هم اون ۱۰,۰۰۰ طلا + ۵۰ اعتبار هدیه می‌گیره!\n"
        
        kb = [[{"text": "💰 دریافت پاداش", "callback_data": "claim_referral_bonus"}], [{"text": "🔙 بازگشت", "callback_data": "back_main"}]]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def menu_shop(self, user_id):
        txt = "💳 *فروشگاه*\n\nلطفاً پکیج مورد نظر خود را انتخاب کنید:"
        kb = [
            [{"text": "🌟 پکیج شروع", "callback_data": "shop_package_starter"}],
            [{"text": "⚔️ پکیج تهاجمی", "callback_data": "shop_package_offensive"}],
            [{"text": "🛡️ پکیج دفاعی", "callback_data": "shop_package_defensive"}],
            [{"text": "💰 پکیج طلا", "callback_data": "shop_package_gold"}],
            [{"text": "👑 پکیج نهایی", "callback_data": "shop_package_ultimate"}],
            [{"text": "🕵️ پکیج جاسوسی", "callback_data": "shop_package_spy"}],
            [{"text": "⭐ پکیج اعتبار", "callback_data": "shop_package_reputation"}],
            [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
        ]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def shop_package_detail(self, user_id, package_id):
        if package_id not in PACKAGES:
            self.send_message(user_id, "❌ پکیج یافت نشد.")
            return
        pkg = PACKAGES[package_id]
        txt = f"{pkg['name']}\n━━━━━━━━━━━━━━━━\n"
        for item, cnt in pkg.get("items", {}).items():
            txt += f"• {cnt} عدد {ITEM_NAMES_FA.get(item, item)}\n"
        txt += f"\n💰 قیمت: {pkg['price_toman']:,} تومان\n"
        txt += f"\n📲 برای خرید با ادمین تماس بگیرید:\nhttps://ble.ir/wzxqrmt"
        kb = [[{"text": "🔙 بازگشت به فروشگاه", "callback_data": "menu_shop"}]]
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def menu_help(self, user_id):
        return {"text": "📖 *راهنمای جامع*\n\nبخش مورد نظر را انتخاب کنید:", "reply_markup": {"inline_keyboard": [
            [{"text": "🎖️ مبانی", "callback_data": "help_basics"}, {"text": "⚔️ ارتش", "callback_data": "help_army"}],
            [{"text": "🏗️ ساختمان", "callback_data": "help_buildings"}, {"text": "⭐ افتخارات", "callback_data": "help_honor"}],
            [{"text": "🏰 دیپلماسی", "callback_data": "help_diplomacy"}, {"text": "🏦 بانک", "callback_data": "help_bank"}],
            [{"text": "📦 سایر", "callback_data": "help_other"}, {"text": "🔙 بازگشت", "callback_data": "back_main"}]
        ]}}

    def help_basics_menu(self, user_id):
        txt = "🎖️ *مبانی فرماندهی*\n━━━━━━━━━━━━━━━━\n\n"
        txt += "💰 *طلا:* پول اصلی بازی. از ساختمان‌ها، غنیمت حمله و مالیات به دست می‌آید.\n\n"
        txt += "🌾 *غذا:* هر شهروند روزی ۳ غذا مصرف می‌کند. با جیره‌گاه، پالایشگاه و بندر تولید می‌شود.\n\n"
        txt += "😊 *روحیه:* با ساختن باشگاه افسران و بیمارستان و غذای کافی افزایش می‌یابد.\n\n"
        txt += "👥 *جمعیت:* با ساختن پناهگاه افزایش می‌یابد. هر ۱۰۰ نفر جمعیت = +۵ سقف نیرو.\n\n"
        txt += "🏛️ *پادگان نظامی:* هر پادگان +۳۰ سقف نیرو.\n\n"
        txt += "📈 *درآمد ساعتی:* مجموع تولید طلا و غذای ساختمان‌ها.\n\n"
        txt += "💰 *مالیات:* هفته‌ای یکبار از مردم مالیات بگیر.\n\n"
        txt += "🌾 *برداشت:* هر ساعت از جیره‌گاه‌ها محصول برداشت کن.\n\n"
        txt += "🔧 *تعمیرات:* ساختمان‌ها هر ۷ روز نیاز به تعمیر دارند.\n\n"
        txt += "🏦 *وام:* درخواست وام با تأیید مدیریت.\n\n"
        txt += "🛡️ *بیمه:* با ۱۰۰۰ طلا، ۲۴ ساعت منابع خود را بیمه کن.\n\n"
        txt += "🏪 *حراجی:* هر روز ۳ آیتم با تخفیف ویژه.\n\n"
        txt += "📋 *ماموریت:* ۳ ماموریت روزانه با پاداش.\n\n"
        txt += "✨ *ریست برای مارشال‌ها:* درجه ۱۸ می‌تواند با ریست منابع، پاداش بگیرد (حداکثر ۳ بار).\n\n"
        txt += "💬 *چت اتحاد:* با دستور /message در اتحاد خود پیام بفرست."
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_help"}]]}}

    def help_army_menu(self, user_id):
        txt = "⚔️ *ارتش و نبرد*\n━━━━━━━━━━━━━━━━\n\n"
        txt += "*نیروهای قابل آموزش:*\n"
        txt += "• 🎖️ سرباز: قدرت ۵ | ۱۰ طلا | ۲۰ غذا\n"
        txt += "• 🔫 کماندو: قدرت ۱۰ | ۲۰ طلا | ۴۰ غذا\n"
        txt += "• 🎯 تک‌تیرانداز: قدرت ۷ | ۱۵ طلا | ۳۰ غذا\n"
        txt += "• 💣 توپخانه: قدرت ۲۰ | ۵۰ طلا | ۱۰۰ غذا\n"
        txt += "• 🛡️ تانک: قدرت ۵۰ | ۸۰ طلا | ۱۵۰ غذا\n"
        txt += "• 💉 پزشک رزمی: قدرت ۲۵ | ۴۰ طلا | ۶۰ غذا\n\n"
        txt += "*تجهیزات تهاجمی:*\n"
        txt += "• 🔫 مسلسل: +۵۰٪ قدرت سرباز\n"
        txt += "• 🚀 موشک‌انداز: +۵۰٪ قدرت کماندو\n"
        txt += "• 🔭 دراگونوف: +۵۰٪ قدرت تک‌تیرانداز\n"
        txt += "• 🏗️ لانچر موشک: +۸۰٪ قدرت توپخانه\n"
        txt += "• 📻 بیسیم: +۲۰٪ قدرت کل ارتش\n\n"
        txt += "*تجهیزات دفاعی:*\n"
        txt += "• 🦺 جلیقه ضدگلوله: -۱۰٪ آسیب\n"
        txt += "• 🥷 لباس استتار: -۱۵٪ آسیب\n"
        txt += "• 🔗 سیم خاردار: +۲۰٪ دفاع\n"
        txt += "• 🗼 برج دیده‌بانی: +۳۰٪ دفاع\n"
        txt += "• 💥 میدان مین: -۳۰٪ قدرت مهاجم\n\n"
        txt += "*نکات نبرد:*\n"
        txt += "• فقط به اهداف بالای ۲۰٪ قدرت خودت حمله کن\n"
        txt += "• هر روز حداکثر ۱۰ حمله + پاداش درجه\n"
        txt += "• شانس پیروزی بر اساس قدرت محاسبه می‌شود\n"
        txt += "• غنیمت: ۱۵٪ طلا و غذای دشمن\n"
        txt += "• بیمارستان صحرایی: -۲۰٪ تلفات"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_help"}]]}}

    def help_buildings_menu(self, user_id):
        txt = "🏗️ *ساختمان‌ها*\n━━━━━━━━━━━━━━━━\n\n"
        txt += "🪖 پناهگاه: +۵۰ نفر جمعیت (۳۰ طلا)\n"
        txt += "🍞 جیره‌گاه: +۱۰۰ غذا/ساعت (۲۵ طلا)\n"
        txt += "🏭 کارخانه اسلحه: +۱۵ طلا/ساعت (۵۰ طلا) - درجه ۲\n"
        txt += "🏛️ پادگان نظامی: +۳۰ سقف نیرو (۲۰۰ طلا) - درجه ۳\n"
        txt += "⛽ مخزن سوخت: +۵۰ طلا/ساعت (۵۰۰ طلا) - درجه ۳\n"
        txt += "🏥 بیمارستان صحرایی: -۲۰٪ تلفات (۱۰۰ طلا) - درجه ۴\n"
        txt += "🍻 باشگاه افسران: +۱۰٪ درآمد (۸۰ طلا) - درجه ۵\n"
        txt += "🛢️ پالایشگاه: +۱۰۰ غذا/ساعت (۴۰۰ طلا) - درجه ۵\n"
        txt += "📦 انبار تسلیحات: +۲۰ طلا/ساعت (۱۲۰ طلا) - درجه ۶\n"
        txt += "🚢 بندر: +۳۰ طلا و +۳۰ غذا (۳۰۰ طلا) - درجه ۷\n\n"
        txt += "💡 قیمت مخزن سوخت، پالایشگاه و بندر به صورت تصاعدی افزایش می‌یابد (۱.۲ برابر هر سطح)."
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_help"}]]}}

    def help_honor_menu(self, user_id):
        txt = "⭐ *افتخارات*\n━━━━━━━━━━━━━━━━\n\n"
        txt += "*اعتبار (Reputation):*\n"
        txt += "• حمله موفق: +۱۰\n"
        txt += "• دفاع موفق: +۵\n"
        txt += "• بیانیه: +۲\n"
        txt += "• دعوت دوست: +۵۰\n\n"
        txt += "*تخفیف اعتبار:*\n"
        txt += "• ۰-۴۹: ۰٪\n"
        txt += "• ۵۰-۱۴۹: ۲٪\n"
        txt += "• ۱۵۰-۳۹۹: ۵٪\n"
        txt += "• ۴۰۰-۹۹۹: ۸٪\n"
        txt += "• ۱۰۰۰+: ۱۲٪\n\n"
        txt += "🎖️ *۱۸ درجه نظامی:* از سرباز وظیفه تا مارشال بزرگ.\n\n"
        txt += "🏆 *۲۰ دستاورد:* با پاداش اعتبار"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_help"}]]}}

    def help_diplomacy_menu(self, user_id):
        txt = "🏰 *دیپلماسی*\n━━━━━━━━━━━━━━━━\n\n"
        txt += "*اتحادها با ۶ نقش:*\n"
        txt += "👑 رهبر، ⭐ معاون، 🎖️ ژنرال، 💰 خزانه‌دار، 🕵️ جاسوس، 👤 عضو\n\n"
        txt += "*چت اتحاد:* با دستور /message\n\n"
        txt += "*انتقال طلا:* ۵٪ کارمزد، حداکثر ۳ بار در روز\n\n"
        txt += "*رفرال پلکانی:*\n"
        txt += "• هر دعوت: ۱۰,۰۰۰ طلا + ۵۰ اعتبار\n"
        txt += "• ۱۰ نفر: +۵,۰۰۰ طلا + عنوان «مبلغ»\n"
        txt += "• ۵۰ نفر: +۵۰,۰۰۰ طلا + عنوان «سفیر»\n"
        txt += "• ۲۰۰ نفر: +۲۰۰,۰۰۰ طلا + عنوان «افسانه»\n\n"
        txt += "*بیانیه:* در کانال رسمی منتشر می‌شود (لینک ممنوع)\n\n"
        txt += "*گزارش تخلف:* از منوی ارتباط با سازنده"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_help"}]]}}

    def help_bank_menu(self, user_id):
        txt = "🏦 *بانک مرکزی*\n━━━━━━━━━━━━━━━━\n\n"
        txt += "💰 *درخواست وام بانکی:*\n"
        txt += "• مبلغ ۱۰,۰۰۰ تا ۵۰,۰۰۰ طلا\n"
        txt += "• بازپرداخت اقساطی (۵ تا ۲۰ روز)\n"
        txt += "• نیاز به تأیید مدیریت\n\n"
        txt += "📈 *حساب قرض‌الحسنه:*\n"
        txt += "• قرض دادن/گرفتن بین بازیکنان\n"
        txt += "• بدون سود (فقط کارمزد ۱٪ بانک)\n"
        txt += "• مدت بازپرداخت: ۱ تا ۳۰ روز\n"
        txt += "• نیاز به تأیید مدیریت\n\n"
        txt += "🎁 *کد تخفیف:*\n"
        txt += "• هر بار که کد فعال باشد، می‌توانید یک کد تخفیف دریافت کنید\n"
        txt += "• کد را در فروشگاه تجهیزات و ساختمان‌ها وارد کنید\n"
        txt += "• تخفیف درصدی روی قیمت اعمال می‌شود"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_help"}]]}}

    def help_other_menu(self, user_id):
        txt = "📦 *سایر امکانات*\n━━━━━━━━━━━━━━━━\n\n"
        txt += "🎰 گردونه شانس: هر ۲۴ ساعت یک بار رایگان\n"
        txt += "🏛️ تالار مشاهیر: برترین نبردهای تاریخ\n"
        txt += "💳 فروشگاه: ۷ پکیج ویژه تومانی\n"
        txt += "📰 اخبار: اطلاعیه‌های بازی\n"
        txt += "📞 تیکت پشتیبانی: ارتباط با مدیریت\n"
        txt += "🔔 اعلان‌ها: رویدادهای مهم\n"
        txt += "📊 نظرسنجی: رای دادن به قابلیت‌های جدید\n"
        txt += "📋 ماموریت: ۳ ماموریت روزانه با پاداش\n"
        txt += "⚙️ تنظیمات: تغییر نام پایگاه\n"
        txt += "🏪 حراجی: تخفیف ویژه تا ۶۰٪\n"
        txt += "🏦 وام بانکی: نیاز به تأیید مدیریت\n"
        txt += "📈 قرض‌الحسنه: قرض بین بازیکنان\n"
        txt += "✨ ریست برای مارشال‌ها: درجه ۱۸ = فرصت ریست (حداکثر ۳ بار)"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_help"}]]}}

    def menu_apex(self, user_id):
        rank = get_player_rank(user_id)
        rank_data = COMMANDER_RANKS[rank]
        xp = game_state.get("player_rank_xp", {}).get(str(user_id), 0)
        guide = APEX_GUIDE.get(rank, "")
        next_rank = rank + 1 if rank < 18 else None
        next_data = COMMANDER_RANKS.get(next_rank) if next_rank else None
        rebirth_count = game_state["players"][str(user_id)].get("rebirth_count", 0)
        rebirth_text = f"\n🔥 تعداد ریست: {rebirth_count}" if rebirth_count > 0 else ""
        txt = f"📖 *گروهبان Apex*\n━━━━━━━━━━━━━━━━\n\n{guide}\n\n━━━━━━━━━━━━━━━━\n🎖️ درجه: {rank_data['emoji']} *{rank_data['name']}*\n📊 XP: {xp:,}\n✨ پاداش ویژه: {rank_data.get('desc', 'ندارد')}{rebirth_text}"
        if next_data:
            txt += f"\n\n🔜 درجه بعدی: {next_data['emoji']} {next_data['name']}\n📊 XP لازم: {max(0, next_data['xp_required'] - xp):,}\n✨ پاداش بعدی: {next_data.get('desc', 'ندارد')}"
        if rank == 18:
            txt += f"\n\n🌟 *قابلیت ویژه:* می‌توانی با ریست منابع، پاداش و عنوان جدید بگیری! از منوی امکانات ویژه اقدام کن."
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}

    def menu_special(self, user_id):
        rank = get_player_rank(user_id)
        rebirth_button = []
        if rank >= 18:
            rebirth_button = [{"text": "✨ ریست با پاداش (فقط مارشال)", "callback_data": "rebirth_for_marshal"}]
        kb = [
            [{"text": "🎰 گردونه شانس", "callback_data": "wheel_spin"}],
            [{"text": "🏛️ تالار مشاهیر", "callback_data": "hall_of_fame"}],
            [{"text": "🏆 دستاوردها", "callback_data": "menu_achievements"}],
        ]
        if rebirth_button:
            kb.append(rebirth_button)
        kb.append([{"text": "🔙 بازگشت", "callback_data": "back_main"}])
        return {"text": "📦 *امکانات ویژه*", "reply_markup": {"inline_keyboard": kb}}

    def wheel_spin(self, user_id):
        p = game_state["players"][str(user_id)]
        if p.get("last_wheel_date") == date.today().isoformat():
            self.send_message(user_id, "🎰 امروز شانست رو امتحان کردی!")
            return
        prize = random.choice(WHEEL_PRIZES)
        prize["effect"](p)
        p["last_wheel_date"] = date.today().isoformat()
        save_data()
        self.send_message(user_id, f"🎰 *گردونه شانس*\n\n{prize['text']}")

    def hall_of_fame(self, user_id):
        battles = [b for b in game_state.get("battles", []) if b["attacker_power"] + b["defender_power"] > 1000]
        battles.sort(key=lambda x: x["time"], reverse=True)
        if not battles:
            self.send_message(user_id, "🏛️ هنوز نبرد بزرگی ثبت نشده.")
            return
        txt = "🏛️ *تالار مشاهیر*\n\n"
        for i, b in enumerate(battles[:10], 1):
            att = game_state["players"].get(b["attacker"], {}).get("kingdom_name", "?")
            defe = game_state["players"].get(b["defender"], {}).get("kingdom_name", "?")
            winner = att if b["winner"] == "attacker" else defe
            txt += f"{i}. ⚔️ {att} ({b['attacker_power']}) 🆚 {defe} ({b['defender_power']}) 🏆 {winner}\n"
        self.send_message(user_id, txt)

    def menu_achievements(self, user_id):
        uid = str(user_id)
        achievements = game_state.get("player_achievements", {}).get(uid, {})
        txt = "🏆 *دستاوردهای شما*\n\n"
        for ach_id, ach_data in ACHIEVEMENTS.items():
            earned = achievements.get(ach_id, False)
            status = "✅" if earned else "🔒"
            txt += f"{status} {ach_data['emoji']} *{ach_data['name']}*: {ach_data['desc']} (+{ach_data['reward']}⭐)\n"
        return {"text": txt, "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_special"}]]}}

    def menu_settings(self, user_id):
        rep = game_state["players"][str(user_id)].get("reputation", 0)
        return {"text": "⚙️ *تنظیمات*", "reply_markup": {"inline_keyboard": [[{"text": f"✏️ تغییر نام پایگاه ({get_discounted_price(PRICES['change_name'], rep)} طلا)", "callback_data": "rename_kingdom"}], [{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}

    def menu_notifications(self, user_id):
        notifs = game_state.get("notifications", {}).get(str(user_id), [])
        notifs.reverse()
        if not notifs:
            return {"text": "🔔 هیچ اعلانی ندارید.", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        for n in notifs:
            n["read"] = True
        save_data()
        txt = "🔔 *اعلان‌های شما*\n━━━━━━━━━━━━━━━━\n"
        for n in notifs[:20]:
            icon = "⚔️" if "حمله" in n.get("title", "") else "🎫" if "تیکت" in n.get("title", "") else "🏪" if "حراجی" in n.get("title", "") else "💰" if "وام" in n.get("title", "") else "📢" if "پیام" in n.get("title", "") else "🔔"
            txt += f"{icon} *{n.get('title', 'اعلان')}*\n{n.get('message', '')}\n📅 {datetime.fromtimestamp(n.get('time', time.time())).strftime('%Y/%m/%d %H:%M')}\n\n"
        kb = [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def send_notification(self, user_id, title, message, notif_type="broadcast"):
        game_state.setdefault("notifications", {}).setdefault(str(user_id), []).append({
            "title": title,
            "message": message,
            "time": time.time(),
            "read": False,
            "type": notif_type
        })
        if len(game_state["notifications"][str(user_id)]) > 50:
            game_state["notifications"][str(user_id)] = game_state["notifications"][str(user_id)][-50:]
        save_data()

    def get_polls_text(self, user_id):
        active_polls = [p for p in game_state.get("polls", []) if p.get("active", True) and p.get("end_time", 0) > time.time()]
        if not active_polls:
            return "📊 هیچ نظرسنجی فعالی وجود ندارد."
        
        txt = "📊 *نظرسنجی‌های فعال*\n━━━━━━━━━━━━━━━━\n"
        for poll in active_polls:
            voted = str(user_id) in poll.get("voters", [])
            txt += f"📌 *{poll['question']}*\n"
            total_votes = sum(poll.get("votes", {}).values())
            for i, opt in enumerate(poll["options"]):
                count = poll.get("votes", {}).get(str(i), 0)
                percent = int(count / total_votes * 100) if total_votes > 0 else 0
                txt += f"{i+1}. {opt} - {count} رای ({percent}%)\n"
            txt += f"{'✅ شما رای داده‌اید' if voted else '❌ هنوز رای نداده‌اید'}\n━━━━━━━━━━━━━━━━\n"
        return txt

    def get_polls_keyboard(self, user_id):
        active_polls = [p for p in game_state.get("polls", []) if p.get("active", True) and p.get("end_time", 0) > time.time()]
        kb = []
        for poll in active_polls:
            if str(user_id) not in poll.get("voters", []):
                for i, opt in enumerate(poll["options"]):
                    kb.append([{"text": f"🗳️ {opt}", "callback_data": f"poll_vote_{poll['id']}_{i}"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": "back_main"}])
        return {"inline_keyboard": kb}

    def menu_polls(self, user_id):
        txt = self.get_polls_text(user_id)
        kb = self.get_polls_keyboard(user_id)
        return {"text": txt, "reply_markup": kb}

    def menu_support(self, user_id):
        user_tickets = [t for t in game_state.get("tickets", []) if t["user_id"] == str(user_id)]
        open_tickets = len([t for t in user_tickets if t["status"] == "open"])
        avg_response_time = self.get_user_avg_response_time(user_id)
        stats_text = f"\n📊 تیکت‌های باز: {open_tickets}\n⏱️ میانگین پاسخ: {avg_response_time}" if avg_response_time else ""
        return {"text": f"📞 *ارتباط با سازنده*\n\nلطفاً نوع درخواست خود را انتخاب کنید:{stats_text}", "reply_markup": {"inline_keyboard": [
            [{"text": "❓ سوالات رایج (FAQ)", "callback_data": "faq_menu"}],
            [{"text": "🎫 تیکت پشتیبانی جدید", "callback_data": "new_ticket"}],
            [{"text": "📋 تیکت‌های من", "callback_data": "my_tickets"}],
            [{"text": "🚨 گزارش تخلف", "callback_data": "report_violation"}],
            [{"text": "🔙 بازگشت", "callback_data": "back_main"}]
        ]}}

    def get_user_avg_response_time(self, user_id):
        closed_tickets = [t for t in game_state.get("tickets", []) if t["user_id"] == str(user_id) and t.get("answer_time") and t.get("time")]
        if not closed_tickets:
            return None
        total_time = sum(t["answer_time"] - t["time"] for t in closed_tickets)
        avg_hours = total_time / len(closed_tickets) / 3600
        return f"{avg_hours:.1f} ساعت"

    def faq_menu(self, user_id):
        faq_list = game_state.get("faq", [])
        if not faq_list:
            faq_list = [
                {"question": "💰 چطور طلا بگیرم؟", "answer": "درآمد ساعتی، غنیمت حمله، مالیات هفتگی، دعوت دوست"},
                {"question": "⚔️ چرا نتونستم حمله کنم؟", "answer": "سقف حمله پر شده، هدف حفاظت شده، قدرت هدف کمتر از ۲۰٪ شما"},
                {"question": "🏪 حراجی چطور کار میکنه؟", "answer": "هر روز ۳ آیتم با تخفیف ۲۰ تا ۶۰ درصد"},
                {"question": "🏰 چطور اتحاد بسازم؟", "answer": "منوی اتحاد ← ایجاد اتحاد"},
                {"question": "⭐ چطور اعتبار بگیرم؟", "answer": "حمله موفق (+۱۰)، دفاع موفق (+۵)، بیانیه (+۲)، دعوت دوست (+۵۰)"},
                {"question": "🎖️ پاداش درجه چیه؟", "answer": "تخفیف آموزش، افزایش سقف حمله، قفل تجهیزات جدید"},
                {"question": "✨ ریست برای مارشال‌ها چیست؟", "answer": "درجه ۱۸ می‌تواند منابع را ریست کند و پاداش بگیرد (حداکثر ۳ بار)"},
                {"question": "🏦 بانک مرکزی چیست؟", "answer": "وام بانکی، قرض‌الحسنه بین بازیکنان، کد تخفیف"}
            ]
            game_state["faq"] = faq_list
            save_data()
        txt = "❓ *سوالات رایج (FAQ)*\n━━━━━━━━━━━━━━━━\n"
        kb = []
        for i, faq in enumerate(faq_list):
            txt += f"{i+1}. {faq['question']}\n"
            kb.append([{"text": f"📖 {faq['question'][:30]}", "callback_data": f"faq_answer_{i}"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_support"}])
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def faq_answer(self, user_id, faq_id):
        faq_list = game_state.get("faq", [])
        if faq_id >= len(faq_list):
            self.send_message(user_id, "❌ سوال یافت نشد.")
            return
        faq = faq_list[faq_id]
        txt = f"❓ *{faq['question']}*\n━━━━━━━━━━━━━━━━\n\n{faq['answer']}"
        kb = [[{"text": "🔙 بازگشت به سوالات", "callback_data": "faq_menu"}]]
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def new_ticket_menu(self, user_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.NEW_TICKET, "step": "category", "cancelable": True}
        save_data()
        kb = [
            [{"text": "🐛 گزارش باگ", "callback_data": "ticket_cat_bug"}],
            [{"text": "💰 مشکل مالی", "callback_data": "ticket_cat_financial"}],
            [{"text": "👥 مشکل کاربری", "callback_data": "ticket_cat_user"}],
            [{"text": "📝 سوال و راهنمایی", "callback_data": "ticket_cat_guide"}],
            [{"text": "📢 پیشنهاد و ایده", "callback_data": "ticket_cat_suggestion"}],
            [{"text": "❌ لغو", "callback_data": "back_main"}]
        ]
        return {"text": "🎫 *تیکت جدید*\n\nدسته‌بندی مشکل خود را انتخاب کنید:", "reply_markup": {"inline_keyboard": kb}}

    def get_priority_from_category(self, category):
        priorities = {
            "bug": {"name": "فوری", "emoji": "🔴", "hours": 6},
            "financial": {"name": "فوری", "emoji": "🔴", "hours": 6},
            "user": {"name": "معمولی", "emoji": "🟡", "hours": 12},
            "guide": {"name": "عادی", "emoji": "🔵", "hours": 24},
            "suggestion": {"name": "عادی", "emoji": "🔵", "hours": 24}
        }
        return priorities.get(category, {"name": "معمولی", "emoji": "🟡", "hours": 12})

    def my_tickets_menu(self, user_id, page=0):
        tickets = [t for t in game_state.get("tickets", []) if t["user_id"] == str(user_id)]
        tickets.reverse()
        if not tickets:
            return {"text": "📋 شما هیچ تیکتی ثبت نکرده‌اید.", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_support"}]]}}
        total = len(tickets)
        pages = max(1, math.ceil(total / 5))
        page = max(0, min(page, pages - 1))
        page_tickets = tickets[page * 5:(page + 1) * 5]
        txt = f"📋 *تیکت‌های شما* (صفحه {page + 1}/{pages})\n━━━━━━━━━━━━━━━━\n"
        status_emoji = {"open": "🟡", "answered": "🟢", "rated": "⭐", "closed": "🔴"}
        for t in page_tickets:
            priority = t.get("priority", {})
            prio_emoji = priority.get("emoji", "🟡")
            rating_star = f" ({'⭐' * t['rating']})" if t.get("rating") else ""
            txt += f"{prio_emoji} {status_emoji.get(t['status'], '🟡')} *{t['title'][:30]}*{rating_star}\n"
            txt += f"   {t.get('category_name', '')} | {datetime.fromtimestamp(t['time']).strftime('%Y/%m/%d')}\n\n"
        kb = []
        for t in page_tickets:
            kb.append([{"text": f"📋 مشاهده {t['title'][:20]}", "callback_data": f"view_ticket_{t['id']}"}])
        nav = []
        if page > 0:
            nav.append({"text": "⬅️ قبلی", "callback_data": f"my_tickets_page_{page - 1}"})
        if page < pages - 1:
            nav.append({"text": "بعدی ➡️", "callback_data": f"my_tickets_page_{page + 1}"})
        if nav:
            kb.append(nav)
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_support"}])
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def view_ticket_detail(self, user_id, ticket_id):
        ticket = None
        for t in game_state.get("tickets", []):
            if t["id"] == ticket_id and t["user_id"] == str(user_id):
                ticket = t
                break
        if not ticket:
            self.send_message(user_id, "❌ تیکت یافت نشد.")
            return
        if ticket["status"] == "answered" and not ticket.get("viewed", False):
            ticket["viewed"] = True
            save_data()
        status_emoji = {"open": "🟡 در انتظار", "answered": "🟢 پاسخ داده شده", "rated": "⭐ امتیاز داده شده", "closed": "🔴 بسته شده"}
        priority = ticket.get("priority", {})
        priority_text = f"{priority.get('emoji', '🟡')} اولویت: {priority.get('name', 'معمولی')} (پاسخ در {priority.get('hours', 12)} ساعت)"
        rating_text = f"\n⭐ امتیاز شما: {'⭐' * ticket['rating']}" if ticket.get("rating") else ""
        comment_text = f"\n💬 نظر شما: {ticket['rating_comment']}" if ticket.get("rating_comment") else ""
        txt = f"🎫 *{ticket['title']}*\n━━━━━━━━━━━━━━━━\n"
        txt += f"📂 دسته: {ticket.get('category_name', 'نامشخص')}\n"
        txt += f"⚡ {priority_text}\n"
        txt += f"📝 *متن:*\n{ticket['message']}\n\n"
        txt += f"📅 تاریخ: {datetime.fromtimestamp(ticket['time']).strftime('%Y/%m/%d %H:%M')}\n"
        txt += f"📊 وضعیت: {status_emoji.get(ticket['status'], '🟡')}{rating_text}{comment_text}\n"
        if ticket.get("answer"):
            txt += f"\n💬 *پاسخ مدیریت:*\n{ticket['answer']}\n"
            txt += f"📅 پاسخ در: {datetime.fromtimestamp(ticket.get('answer_time', ticket['time'])).strftime('%Y/%m/%d %H:%M')}"
        kb = [[{"text": "🔙 بازگشت", "callback_data": "my_tickets"}]]
        if ticket["status"] == "answered" and not ticket.get("rated", False):
            kb.insert(0, [{"text": "⭐ امتیاز به پاسخ", "callback_data": f"rate_ticket_{ticket_id}"}])
        elif ticket["status"] == "rated":
            kb.insert(0, [{"text": "✅ بستن تیکت", "callback_data": f"close_ticket_{ticket_id}"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def rate_ticket_menu(self, user_id, ticket_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_ANSWER_TICKET, "ticket_id": ticket_id, "step": "rating", "cancelable": True}
        save_data()
        kb = [
            [{"text": "⭐⭐⭐⭐⭐ عالی", "callback_data": "ticket_rate_5"}],
            [{"text": "⭐⭐⭐⭐ خوب", "callback_data": "ticket_rate_4"}],
            [{"text": "⭐⭐⭐ متوسط", "callback_data": "ticket_rate_3"}],
            [{"text": "⭐⭐ ضعیف", "callback_data": "ticket_rate_2"}],
            [{"text": "⭐ خیلی بد", "callback_data": "ticket_rate_1"}],
            [{"text": "❌ لغو", "callback_data": "my_tickets"}]
        ]
        self.send_message(user_id, "⭐ به پاسخ مدیریت چه امتیازی میدهید؟", {"inline_keyboard": kb})

    def report_violation_menu(self, user_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.REPORT_VIOLATION, "step": "target", "cancelable": True}
        save_data()
        return {"text": "🚨 *گزارش تخلف*\n\nنام پایگاه متخلف را وارد کنید:", "reply_markup": {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]}}

    def menu_news(self, user_id, page=0):
        news = game_state.get("news", [])
        if not news:
            return {"text": "📰 خبری نیست.", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        total = len(news)
        pages = max(1, math.ceil(total / NEWS_PER_PAGE))
        page = max(0, min(page, pages - 1))
        page_news = news[page * NEWS_PER_PAGE:(page + 1) * NEWS_PER_PAGE]
        txt = f"📰 *اخبار* (صفحه {page + 1}/{pages})\n"
        for n in page_news:
            txt += f"\n🔹 *{n['title']}*\n{n['content']}\n📝 {n['author']} - {datetime.fromtimestamp(n['time']).strftime('%Y/%m/%d')}\n"
        kb = []
        if page > 0:
            kb.append([{"text": "⬅️ قبلی", "callback_data": f"news_page_{page - 1}"}])
        if page < pages - 1:
            kb.append([{"text": "بعدی ➡️", "callback_data": f"news_page_{page + 1}"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": "back_main"}])
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def menu_statement(self, user_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.STATEMENT, "cancelable": True}
        save_data()
        return {"text": "📢 *بیانیه*\nمتن خود را بنویسید:", "reply_markup": {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]}}

    def transfer_outside_menu(self, user_id):
        p = game_state["players"][str(user_id)]
        if game_state.get("daily_transfers", {}).get(str(user_id), 0) >= MAX_TRANSFERS_PER_DAY:
            return {"text": "⛔️ سقف انتقال!", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        if time.time() - p.get("last_transfer_time", 0) < TRANSFER_COOLDOWN:
            return {"text": f"⏳ {int(TRANSFER_COOLDOWN-(time.time()-p['last_transfer_time']))} ثانیه", "reply_markup": {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "back_main"}]]}}
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.TRANSFER_OUTSIDE_NAME, "cancelable": True}
        save_data()
        return {"text": "💰 *انتقال*\nنام پایگاه مقصد:", "reply_markup": {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]}}

    def daily_sale_menu(self, user_id):
        reset_daily_sale()
        sale_items = game_state.get("daily_sale", {})
        if not sale_items:
            text = "🏪 *حراجی امروز*\n\n❌ امروز هیچ آیتمی توی حراجی گذاشته نشده."
            kb = {"inline_keyboard": [[{"text": "🔙 بازگشت", "callback_data": "menu_economy"}]]}
            return {"text": text, "reply_markup": kb}
        txt = "🏪 *حراجی امروز*\n\n"
        kb = []
        for item_id, item in sale_items.items():
            original_price = PRICES.get(item["item"], 0)
            discount_pct = int((1 - item["price"] / original_price) * 100) if original_price > 0 else 0
            user_purchases = game_state.get("daily_sale_used", {}).get(str(user_id), {}).get(item_id, 0)
            remaining = max(0, item["max_per_user"] - user_purchases)
            txt += f"• {ITEM_NAMES_FA.get(item['item'], item['item'])}\n"
            txt += f"  💰 قیمت: {item['price']} طلا ({discount_pct}٪ تخفیف!)\n"
            txt += f"  📊 می‌تونی {remaining} تا بخری\n\n"
            if remaining > 0:
                kb.append([{"text": f"🛒 خرید {ITEM_NAMES_FA.get(item['item'], item['item'])}", "callback_data": f"daily_sale_buy_{item_id}"}])
        if not kb:
            txt += "❌ همه آیتم‌ها رو خریدی!"
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_economy"}])
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def search_country_by_name(self, name):
        for pid, p in game_state["players"].items():
            if p["kingdom_name"].lower() == name.lower():
                return pid, p
        return None, None

    def anti_cheat_check(self):
        now = time.time()
        if now - game_state.get("last_gold_snapshot_time", now) < 3600:
            return
        snap = game_state.get("last_gold_snapshot", {})
        for pid, p in game_state["players"].items():
            old_gold = snap.get(pid, p["gold"])
            income_per_hour, _ = calculate_income(p)
            if p["gold"] - old_gold > income_per_hour * 3 + 10000:
                safe_send(ADMIN_ID, f"⚠️ هشدار طلا:\n{p['kingdom_name']} از {old_gold} به {p['gold']}")
        game_state["last_gold_snapshot"] = {pid: p["gold"] for pid, p in game_state["players"].items()}
        game_state["last_gold_snapshot_time"] = now
        save_data()

    def get_cached_or_calc(self, user_id):
        cached = get_cached_power(user_id)
        if cached:
            return cached
        p = game_state["players"][str(user_id)]
        off = calculate_power(p, is_attacker=True)
        defe, _ = calculate_defense_power(p)
        ginc, finc = calculate_income(p)
        set_cached_power(user_id, off, defe, ginc, finc)
        return off, defe, ginc, finc

    def clean_old_data(self):
        now = time.time()
        game_state["tickets"] = [t for t in game_state.get("tickets", []) if t["status"] != "closed" or (now - t.get("closed_time", now) < 7 * 86400)]
        game_state["battles"] = [b for b in game_state.get("battles", []) if now - b.get("time", now) < 30 * 86400]
        for uid in list(game_state.get("notifications", {}).keys()):
            game_state["notifications"][uid] = [n for n in game_state["notifications"].get(uid, []) if now - n.get("time", now) < 14 * 86400]
        for aid in list(game_state.get("alliance_logs", {}).keys()):
            game_state["alliance_logs"][aid] = [l for l in game_state["alliance_logs"].get(aid, []) if now - l.get("time", now) < 30 * 86400]
        save_data()

    def keep_alive(self):
        while True:
            time.sleep(600)
            try:
                requests.get(f"https://tapi.bale.ai/bot{TOKEN}/getMe", timeout=10)
            except Exception:
                pass

    def admin_reminder(self):
        while True:
            time.sleep(3600)
            try:
                pending_loans = len([l for l in game_state.get("loan_requests", []) if not l.get("processed", False)])
                pending_qard = len([r for r in game_state.get("qard_requests", []) if r.get("status") == "pending"])
                pending_tickets = len([t for t in game_state.get("tickets", []) if t["status"] == "open"])
                pending_reports = len([r for r in game_state.get("reports", []) if not r.get("viewed", False)])
                total_players = len(game_state["players"])
                total_alliances = len(game_state.get("alliances", {}))
                uptime = int(time.time() - game_state.get("bot_start_time", time.time()))
                hours = uptime // 3600
                minutes = (uptime % 3600) // 60
                
                txt = f"📊 *گزارش وضعیت مدیریت* - {datetime.now().strftime('%Y/%m/%d %H:%M')}\n━━━━━━━━━━━━━━━━\n"
                txt += f"🏦 وام‌های در انتظار: {pending_loans}\n"
                txt += f"📈 درخواست قرض: {pending_qard}\n"
                txt += f"🎫 تیکت‌های باز: {pending_tickets}\n"
                txt += f"🚨 گزارش تخلف جدید: {pending_reports}\n"
                txt += f"👥 تعداد بازیکنان: {total_players}\n"
                txt += f"🏰 تعداد اتحادها: {total_alliances}\n"
                txt += f"⏱️ آپتایم بات: {hours} ساعت {minutes} دقیقه\n"
                
                if pending_loans > 0 or pending_qard > 0:
                    txt += f"\n⚠️ *نیاز به اقدام:* درخواست‌های بانکی نیاز به بررسی دارد."
                if pending_tickets > 0:
                    txt += f"\n⚠️ *نیاز به اقدام:* {pending_tickets} تیکت پاسخ داده نشده دارد."
                
                safe_send(ADMIN_ID, txt)
            except Exception as e:
                log_error(f"admin_reminder error: {e}")

    def run_bot_safely(self):
        import threading
        keep_alive_thread = threading.Thread(target=self.keep_alive, daemon=True)
        keep_alive_thread.start()
        reminder_thread = threading.Thread(target=self.admin_reminder, daemon=True)
        reminder_thread.start()
        
        while True:
            try:
                self.run()
            except Exception as e:
                print(f"❌ Bot crashed: {e}")
                print("🔄 Restarting in 10 seconds...")
                time.sleep(10)
                continue

    def run(self):
        print("🤖 ماتریکس وار | نسخه مدرن نظامی")
        print(f"👥 {len(game_state['players'])} پایگاه")
        print(f"🏰 {len(game_state['alliances'])} اتحاد")
        print("🪖 گروهبان Apex آماده خدمت!")

        if "admin_session" not in game_state:
            game_state["admin_session"] = {}
        if "reports" not in game_state:
            game_state["reports"] = []
        if "alliance_logs" not in game_state:
            game_state["alliance_logs"] = {}
        if "phonebook_cache" not in game_state:
            game_state["phonebook_cache"] = {}
        if "qard_requests" not in game_state:
            game_state["qard_requests"] = []
        if "active_qards" not in game_state:
            game_state["active_qards"] = {}
        if "user_promo_code" not in game_state:
            game_state["user_promo_code"] = {}
        if "promo_used_users" not in game_state:
            game_state["promo_used_users"] = []
        save_data()

        reset_daily_attacks()
        reset_daily_sale()
        consume_daily_food()
        check_loans()

        now = time.time()
        last_income = game_state.get("last_income_time", now)
        if now - last_income >= 3600:
            hours = int((now - last_income) // 3600)
            for pid, p in game_state["players"].items():
                gi, fi = calculate_income(p)
                p["gold"] += gi * hours
                p["food"] += fi * hours
            game_state["last_income_time"] = now - ((now - last_income) % 3600)
            save_data()

        last_income_time = time.time()
        last_reset_check = time.time()
        last_backup = time.time()
        last_food_check = time.time()
        last_loan_check = time.time()
        last_sale_check = time.time()
        last_cleanup = time.time()

        self.callback_handlers = {
            "back_main": self._handle_back_main,
            "refresh": self._handle_refresh,
            "menu_army": self._handle_menu_army,
            "menu_build": self._handle_menu_build,
            "menu_alliance": self._handle_menu_alliance,
            "menu_battle": self._handle_menu_battle,
            "menu_economy": self._handle_menu_economy,
            "menu_rank": self._handle_menu_rank,
            "menu_spy": self._handle_menu_spy,
            "menu_referral": self._handle_menu_referral,
            "menu_shop": self._handle_menu_shop,
            "menu_help": self._handle_menu_help,
            "menu_apex": self._handle_menu_apex,
            "menu_special": self._handle_menu_special,
            "menu_achievements": self._handle_menu_achievements,
            "menu_settings": self._handle_menu_settings,
            "menu_notifications": self._handle_menu_notifications,
            "menu_polls": self._handle_menu_polls,
            "menu_support": self._handle_menu_support,
            "menu_news": self._handle_menu_news,
            "menu_statement": self._handle_menu_statement,
            "create_alliance": self._handle_create_alliance,
            "search_alliance": self._handle_search_alliance,
            "collect_tax": self._handle_collect_tax,
            "harvest": self._handle_harvest,
            "transfer_outside": self._handle_transfer_outside,
            "daily_sale_menu": self._handle_daily_sale_menu,
            "daily_missions_menu": self._handle_daily_missions_menu,
            "claim_daily_missions": self._handle_claim_daily_missions,
            "rename_kingdom": self._handle_rename_kingdom,
            "request_loan": self._handle_request_loan,
            "buy_insurance": self._handle_buy_insurance,
            "maintenance_repair": self._handle_maintenance_repair,
            "wheel_spin": self._handle_wheel_spin,
            "hall_of_fame": self._handle_hall_of_fame,
            "claim_referral_bonus": self._handle_claim_referral_bonus,
            "rebirth_for_marshal": self._handle_rebirth_for_marshal,
            "bank_menu": self._handle_bank_menu,
            "bank_loan_menu": self._handle_bank_loan_menu,
            "bank_loan_request_10000": self._handle_bank_loan_request_10000,
            "bank_loan_request_25000": self._handle_bank_loan_request_25000,
            "bank_loan_request_50000": self._handle_bank_loan_request_50000,
            "bank_qard_menu": self._handle_bank_qard_menu,
            "bank_qard_give": self._handle_bank_qard_give,
            "bank_qard_take": self._handle_bank_qard_take,
            "bank_qard_my_requests": self._handle_bank_qard_my_requests,
            "get_promo_code": self._handle_get_promo_code,
            "menu_admin": self._handle_menu_admin,
            "admin_logout": self._handle_admin_logout,
            "admin_stats": self._handle_admin_stats,
            "admin_reset_weekly": self._handle_admin_reset_weekly,
            "admin_toggle_war": self._handle_admin_toggle_war,
            "admin_reset_attacks": self._handle_admin_reset_attacks,
            "admin_broadcast": self._handle_admin_broadcast,
            "admin_phonebook": self._handle_admin_phonebook,
            "admin_loans_panel": self._handle_admin_loans_panel,
            "admin_qard_panel": self._handle_admin_qard_panel,
            "admin_promo_panel": self._handle_admin_promo_panel,
            "admin_create_promo": self._handle_admin_create_promo,
            "admin_approve_qard_": self._handle_admin_approve_qard,
            "admin_tickets_panel": self._handle_admin_tickets_panel,
            "admin_polls_panel": self._handle_admin_polls_panel,
            "admin_sale_panel": self._handle_admin_sale_panel,
            "admin_players_panel": self._handle_admin_players_panel,
            "admin_alliances_panel": self._handle_admin_alliances_panel,
            "admin_news_panel": self._handle_admin_news_panel,
            "admin_manage_alliances": self._handle_admin_manage_alliances,
        }

        while True:
            try:
                now = time.time()

                if now - last_income_time >= 3600:
                    for pid, p in game_state["players"].items():
                        gi, fi = calculate_income(p)
                        p["gold"] += gi
                        p["food"] += fi
                    last_income_time = time.time()
                    game_state["last_income_time"] = last_income_time
                    save_data()

                if now - last_reset_check >= 60:
                    reset_daily_attacks()
                    last_reset_check = now

                if now - last_food_check >= 3600:
                    consume_daily_food()
                    last_food_check = now

                if now - last_loan_check >= 3600:
                    check_loans()
                    last_loan_check = now

                if now - last_sale_check >= 3600:
                    reset_daily_sale()
                    last_sale_check = now

                if now - last_cleanup >= 21600:
                    self.clean_old_data()
                    last_cleanup = now

                if now - last_backup >= 3600:
                    backup_data()
                    last_backup = now

                self.anti_cheat_check()

                updates = self.api_request("getUpdates", {"offset": self.last_update_id + 1, "timeout": 60})

                if updates.get("ok"):
                    for upd in updates.get("result", []):
                        self.last_update_id = upd["update_id"]
                        if "message" in upd:
                            self.handle_message(upd["message"])
                        elif "callback_query" in upd:
                            self.handle_callback_optimized(upd["callback_query"])

                time.sleep(1.0)

            except KeyboardInterrupt:
                print("\n🛑 ماتریکس وار متوقف شد")
                save_data()
                break
            except Exception as e:
                log_error(f"run loop: {e}")
                time.sleep(1)

    # ==================== هندلرهای ساده شده ====================
    def _handle_back_main(self, user_id, data, cid, chat_id, msg_id):
        if str(user_id) in game_state["waiting_for"]:
            del game_state["waiting_for"][str(user_id)]
        for k in list(game_state["waiting_for"].keys()):
            if k.startswith(f"attack_{user_id}_"):
                del game_state["waiting_for"][k]
        save_data()
        if not self.check_channel_membership(user_id):
            self.send_join_channel_message(user_id)
            return
        check_daily_login(user_id)
        return self.main_menu(user_id)

    def _handle_refresh(self, user_id, data, cid, chat_id, msg_id):
        if not self.check_channel_membership(user_id):
            self.send_join_channel_message(user_id)
            return
        check_daily_login(user_id)
        return self.main_menu(user_id)

    def _handle_menu_army(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_army(user_id)

    def _handle_menu_build(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_build(user_id)

    def _handle_menu_alliance(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_alliance(user_id)

    def _handle_menu_battle(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_battle(user_id)

    def _handle_menu_economy(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_economy(user_id)

    def _handle_menu_rank(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_rank(user_id)

    def _handle_menu_spy(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_spy(user_id)

    def _handle_menu_referral(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_referral(user_id)

    def _handle_menu_shop(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_shop(user_id)

    def _handle_menu_help(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_help(user_id)

    def _handle_menu_apex(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_apex(user_id)

    def _handle_menu_special(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_special(user_id)

    def _handle_menu_achievements(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_achievements(user_id)

    def _handle_menu_settings(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_settings(user_id)

    def _handle_menu_notifications(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_notifications(user_id)

    def _handle_menu_polls(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_polls(user_id)

    def _handle_menu_support(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_support(user_id)

    def _handle_menu_news(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_news(user_id)

    def _handle_menu_statement(self, user_id, data, cid, chat_id, msg_id):
        return self.menu_statement(user_id)

    def _handle_create_alliance(self, user_id, data, cid, chat_id, msg_id):
        p = game_state["players"][str(user_id)]
        rep = p.get("reputation", 0)
        price = get_discounted_price(PRICES["create_alliance"], rep)
        if p["gold"] < price:
            self.answer_callback(cid, "❌ طلا کافی نیست", True)
            return
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ALLIANCE_NAME, "price": price, "cancelable": True}
        save_data()
        self.send_message(user_id, f"📝 نام اتحاد (💰 {price} طلا):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
        self.answer_callback(cid)

    def _handle_search_alliance(self, user_id, data, cid, chat_id, msg_id):
        self.search_alliance(user_id)
        self.answer_callback(cid)

    def _handle_collect_tax(self, user_id, data, cid, chat_id, msg_id):
        p = game_state["players"][str(user_id)]
        last_tax = game_state["last_tax_collection"].get(str(user_id), 0)
        if time.time() - last_tax < 7 * 24 * 3600:
            days_left = 7 - int((time.time() - last_tax) / 86400)
            self.answer_callback(cid, f"⏳ {days_left} روز دیگر", True)
            return
        tax = p["population"] * 10
        p["gold"] += tax
        game_state["last_tax_collection"][str(user_id)] = time.time()
        save_data()
        self.answer_callback(cid, f"💰 {tax} طلا دریافت شد")

    def _handle_harvest(self, user_id, data, cid, chat_id, msg_id):
        p = game_state["players"][str(user_id)]
        now = time.time()
        if now - p.get("last_harvest_time", 0) < HARVEST_COOLDOWN:
            mins_left = int((HARVEST_COOLDOWN - (now - p["last_harvest_time"])) // 60)
            self.answer_callback(cid, f"⏳ {mins_left} دقیقه", True)
            return
        harvest = p.get("farm", 0) * 100
        p["food"] += harvest
        p["last_harvest_time"] = now
        save_data()
        self.answer_callback(cid, f"🌾 {harvest} غذا برداشت شد")

    def _handle_transfer_outside(self, user_id, data, cid, chat_id, msg_id):
        return self.transfer_outside_menu(user_id)

    def _handle_daily_sale_menu(self, user_id, data, cid, chat_id, msg_id):
        return self.daily_sale_menu(user_id)

    def _handle_daily_missions_menu(self, user_id, data, cid, chat_id, msg_id):
        return self.daily_missions_menu(user_id)

    def _handle_claim_daily_missions(self, user_id, data, cid, chat_id, msg_id):
        self.claim_daily_missions(user_id)
        self.answer_callback(cid)

    def _handle_rename_kingdom(self, user_id, data, cid, chat_id, msg_id):
        p = game_state["players"][str(user_id)]
        rep = p.get("reputation", 0)
        price = get_discounted_price(PRICES["change_name"], rep)
        if p["gold"] < price:
            self.answer_callback(cid, "❌ طلا کافی نیست", True)
            return
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_RENAME, "price": price, "cancelable": True}
        save_data()
        self.send_message(user_id, f"📝 نام جدید (💰 {price} طلا):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
        self.answer_callback(cid)

    def _handle_request_loan(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.REQUEST_LOAN, "cancelable": True}
        save_data()
        self.send_message(user_id, "🏦 مبلغ وام را وارد کنید (۱۰۰۰ تا ۵۰۰۰۰۰ طلا):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "menu_economy"}]]})
        self.answer_callback(cid)

    def _handle_buy_insurance(self, user_id, data, cid, chat_id, msg_id):
        p = game_state["players"][str(user_id)]
        if p["gold"] < INSURANCE_COST:
            self.answer_callback(cid, "❌ طلا کافی نیست", True)
            return
        p["gold"] -= INSURANCE_COST
        game_state.setdefault("insurance", {})[str(user_id)] = time.time() + INSURANCE_DURATION * 3600
        save_data()
        self.send_message(user_id, f"🛡️ *بیمه فعال شد!*\n💰 {INSURANCE_COST} طلا پرداخت شد.\n⏳ مدت: {INSURANCE_DURATION} ساعت")
        self.answer_callback(cid)

    def _handle_maintenance_repair(self, user_id, data, cid, chat_id, msg_id):
        p = game_state["players"][str(user_id)]
        last_maint = game_state.get("last_maintenance", {}).get(str(user_id), 0)
        if time.time() - last_maint < MAINTENANCE_INTERVAL * 24 * 3600:
            days_left = MAINTENANCE_INTERVAL - int((time.time() - last_maint) / 86400)
            self.answer_callback(cid, f"⏳ {days_left} روز دیگر", True)
            return
        buildings_count = sum(p.get(b, 0) for b in ["house","farm","workshop","hospital","tavern","market","barracks","gold_mine","oil_rig","trade_post"])
        cost = int(buildings_count * MAINTENANCE_COST_RATIO * 100)
        if p["gold"] < cost:
            self.answer_callback(cid, f"❌ {cost} طلا نیاز است", True)
            return
        p["gold"] -= cost
        game_state.setdefault("last_maintenance", {})[str(user_id)] = time.time()
        save_data()
        self.send_message(user_id, f"🔧 *تعمیرات انجام شد!*\n💰 {cost} طلا پرداخت شد.")
        self.answer_callback(cid)

    def _handle_wheel_spin(self, user_id, data, cid, chat_id, msg_id):
        self.wheel_spin(user_id)
        self.answer_callback(cid)

    def _handle_hall_of_fame(self, user_id, data, cid, chat_id, msg_id):
        self.hall_of_fame(user_id)
        self.answer_callback(cid)

    def _handle_claim_referral_bonus(self, user_id, data, cid, chat_id, msg_id):
        ref = game_state["referrals"].get(str(user_id), {"count": 0, "bonus": 0})
        if ref["bonus"] <= 0:
            self.answer_callback(cid, "❌ پاداشی نیست", True)
            return
        referral_count = ref["count"]
        bonus_extra = 0
        title_extra = ""
        if referral_count >= 200 and not ref.get("level_3_received", False):
            bonus_extra = 200000
            title_extra = "\n🏆 عنوان جدید: *افسانه*"
            ref["level_3_received"] = True
        elif referral_count >= 50 and not ref.get("level_2_received", False):
            bonus_extra = 50000
            title_extra = "\n🏆 عنوان جدید: *سفیر*"
            ref["level_2_received"] = True
        elif referral_count >= 10 and not ref.get("level_1_received", False):
            bonus_extra = 5000
            title_extra = "\n🏆 عنوان جدید: *مبلغ*"
            ref["level_1_received"] = True
        total_bonus = ref["bonus"] + bonus_extra
        game_state["players"][str(user_id)]["gold"] += total_bonus
        ref["bonus"] = 0
        save_data()
        self.send_message(user_id, f"✅ {total_bonus} طلا دریافت شد{title_extra}")
        self.answer_callback(cid)

    def _handle_rebirth_for_marshal(self, user_id, data, cid, chat_id, msg_id):
        rank = get_player_rank(user_id)
        if rank < 18:
            self.answer_callback(cid, "❌ این قابلیت فقط برای مارشال بزرگ (درجه ۱۸) است!", True)
            return
        rebirth_count = game_state["players"][str(user_id)].get("rebirth_count", 0)
        if rebirth_count >= 3:
            self.answer_callback(cid, "❌ شما قبلاً ۳ بار ریست کرده‌اید!", True)
            return
        self.rebirth_for_marshal(user_id)
        self.answer_callback(cid, "✅ ریست انجام شد! به منوی اصلی بروید.")
        menu = self.main_menu(user_id)
        if menu:
            self.edit_message(chat_id, msg_id, menu["text"], menu["reply_markup"])

    def _handle_bank_menu(self, user_id, data, cid, chat_id, msg_id):
        return self.bank_menu(user_id)

    def _handle_bank_loan_menu(self, user_id, data, cid, chat_id, msg_id):
        return self.bank_loan_menu(user_id)

    def _handle_bank_loan_request_10000(self, user_id, data, cid, chat_id, msg_id):
        self.request_bank_loan(user_id, 10000)
        self.answer_callback(cid)

    def _handle_bank_loan_request_25000(self, user_id, data, cid, chat_id, msg_id):
        self.request_bank_loan(user_id, 25000)
        self.answer_callback(cid)

    def _handle_bank_loan_request_50000(self, user_id, data, cid, chat_id, msg_id):
        self.request_bank_loan(user_id, 50000)
        self.answer_callback(cid)

    def _handle_bank_qard_menu(self, user_id, data, cid, chat_id, msg_id):
        return self.bank_qard_menu(user_id)

    def _handle_bank_qard_give(self, user_id, data, cid, chat_id, msg_id):
        if not self.check_rate_limit(user_id):
            self.answer_callback(cid, "⏳ زیاد درخواست دادی", True)
            return
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.BANK_QARD_GIVE_TARGET, "cancelable": True}
        save_data()
        self.send_message(user_id, "👤 نام بازیکن وام‌گیرنده را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "bank_qard_menu"}]]})
        self.answer_callback(cid)

    def _handle_bank_qard_take(self, user_id, data, cid, chat_id, msg_id):
        if not self.check_rate_limit(user_id):
            self.answer_callback(cid, "⏳ زیاد درخواست دادی", True)
            return
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.BANK_QARD_TAKE_TARGET, "cancelable": True}
        save_data()
        self.send_message(user_id, "👤 نام بازیکن وام‌دهنده را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "bank_qard_menu"}]]})
        self.answer_callback(cid)

    def _handle_bank_qard_my_requests(self, user_id, data, cid, chat_id, msg_id):
        requests = [r for r in game_state.get("qard_requests", []) if r.get("lender_id") == str(user_id) or r.get("borrower_id") == str(user_id)]
        if not requests:
            self.send_message(user_id, "📭 هیچ درخواست قرضی ندارید.")
            self.answer_callback(cid)
            return
        txt = "📋 *درخواست‌های قرض شما*\n━━━━━━━━━━━━━━━━\n"
        for r in requests:
            lender = game_state["players"].get(r["lender_id"], {}).get("kingdom_name", "?")
            borrower = game_state["players"].get(r["borrower_id"], {}).get("kingdom_name", "?")
            status_text = "در انتظار تأیید" if r["status"] == "pending" else "تأیید شده" if r["status"] == "approved" else r["status"]
            txt += f"• {lender} → {borrower}\n  مبلغ: {r['amount']:,} طلا | مدت: {r['days']} روز | وضعیت: {status_text}\n\n"
        kb = [[{"text": "🔙 بازگشت", "callback_data": "bank_qard_menu"}]]
        self.send_message(user_id, txt, {"inline_keyboard": kb})
        self.answer_callback(cid)

    def _handle_get_promo_code(self, user_id, data, cid, chat_id, msg_id):
        if not self.check_rate_limit(user_id):
            self.answer_callback(cid, "⏳ زیاد درخواست دادی", True)
            return
        self.get_promo_code_for_user(user_id)
        self.answer_callback(cid)

    def _handle_menu_admin(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        if not self.check_rate_limit(user_id):
            self.answer_callback(cid, "⏳ زیاد درخواست دادی", True)
            return
        menu = self.menu_admin(user_id)
        if menu:
            self.edit_message(chat_id, msg_id, menu["text"], menu["reply_markup"])
        self.answer_callback(cid)

    def _handle_admin_logout(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_logout(user_id)
        menu = self.main_menu(user_id)
        if menu:
            self.edit_message(chat_id, msg_id, menu["text"], menu["reply_markup"])
        self.answer_callback(cid)

    def _handle_admin_stats(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_stats(user_id)
        self.answer_callback(cid)

    def _handle_admin_reset_weekly(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_reset_weekly(user_id)
        self.answer_callback(cid)

    def _handle_admin_toggle_war(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_toggle_war(user_id)
        self.answer_callback(cid)

    def _handle_admin_reset_attacks(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_reset_attacks(user_id)
        self.answer_callback(cid)

    def _handle_admin_broadcast(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_broadcast(user_id)
        self.answer_callback(cid)

    def _handle_admin_phonebook(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        return self.admin_phonebook_menu(user_id)

    def _handle_admin_loans_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_loans_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_qard_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_qard_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_promo_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_promo_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_create_promo(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.PROMO_CODE_CREATE, "step": "discount", "cancelable": True}
        save_data()
        self.send_message(user_id, "🏷️ چند درصد تخفیف؟ (عدد وارد کنید):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_promo_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_approve_qard(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        request_id = data.replace("admin_approve_qard_", "")
        self.approve_qard_request(user_id, request_id)
        self.admin_qard_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_tickets_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_tickets_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_polls_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_polls_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_sale_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_sale_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_players_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_players_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_alliances_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_alliances_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_news_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_news_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_manage_alliances(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_manage_alliances_menu(user_id)
        self.answer_callback(cid)

    # ==================== هندلرهای رتبه‌بندی ====================
    def _handle_rank_power(self, user_id, data, cid, chat_id, msg_id):
        return self.rank_power_menu(user_id)

    def _handle_rank_reputation(self, user_id, data, cid, chat_id, msg_id):
        return self.rank_reputation_menu(user_id)

    def _handle_rank_wealth(self, user_id, data, cid, chat_id, msg_id):
        return self.rank_wealth_menu(user_id)

    def _handle_rank_victories(self, user_id, data, cid, chat_id, msg_id):
        return self.rank_victories_menu(user_id)

    def _handle_rank_xp(self, user_id, data, cid, chat_id, msg_id):
        return self.rank_xp_menu(user_id)

    # ==================== هندلرهای اصلی callback ====================
    def handle_callback_optimized(self, cb):
        data = cb["data"]
        user_id = cb["from"]["id"]
        cid = cb["id"]
        msg = cb["message"]
        chat_id = msg["chat"]["id"]
        msg_id = msg["message_id"]

        if not check_rate(user_id):
            self.answer_callback(cid, "⏳ زیاد درخواست دادی", True)
            return
        if not self.check_rate_limit(user_id):
            self.answer_callback(cid, "⏳ زیاد درخواست دادی، کمی صبر کن!", True)
            return
        if str(user_id) in game_state.get("banned_kingdoms", []) and not data.startswith("admin_"):
            self.answer_callback(cid, "⛔️ بن شده‌اید", True)
            return

        clean_expired_wars()
        reset_daily_attacks()
        reset_daily_sale()
        check_loans()

        if not self.check_channel_membership(user_id):
            self.send_join_channel_message(user_id)
            self.answer_callback(cid, "❌ ابتدا در کانال عضو شوید!", True)
            return

        handler = None
        for prefix, h in self.callback_handlers.items():
            if data == prefix:
                handler = h
                break

        if not handler:
            if data.startswith("rank_power"):
                handler = self._handle_rank_power
            elif data.startswith("rank_reputation"):
                handler = self._handle_rank_reputation
            elif data.startswith("rank_wealth"):
                handler = self._handle_rank_wealth
            elif data.startswith("rank_victories"):
                handler = self._handle_rank_victories
            elif data.startswith("rank_xp"):
                handler = self._handle_rank_xp
            elif data.startswith("shop_package_"):
                handler = self._handle_shop_package
            elif data.startswith("help_"):
                handler = self._handle_help
            elif data.startswith("faq_answer_"):
                handler = self._handle_faq_answer
            elif data.startswith("ticket_cat_"):
                handler = self._handle_ticket_cat
            elif data.startswith("view_ticket_"):
                handler = self._handle_view_ticket
            elif data.startswith("close_ticket_"):
                handler = self._handle_close_ticket
            elif data.startswith("rate_ticket_"):
                handler = self._handle_rate_ticket
            elif data.startswith("my_tickets_page_"):
                handler = self._handle_my_tickets_page
            elif data.startswith("news_page_"):
                handler = self._handle_news_page
            elif data.startswith("bulk_train_"):
                handler = self._handle_bulk_train
            elif data.startswith("bulk_buy_"):
                handler = self._handle_bulk_buy
            elif data.startswith("bulk_build_"):
                handler = self._handle_bulk_build
            elif data.startswith("equipment_offensive"):
                handler = self._handle_equipment_offensive
            elif data.startswith("equipment_defensive"):
                handler = self._handle_equipment_defensive
            elif data.startswith("attack_select_"):
                handler = self._handle_attack_select
            elif data.startswith("attack_set_"):
                handler = self._handle_attack_set
            elif data.startswith("attack_confirm_"):
                handler = self._handle_attack_confirm
            elif data.startswith("spy_select_"):
                handler = self._handle_spy_select
            elif data.startswith("poll_vote_"):
                handler = self._handle_poll_vote
            elif data.startswith("admin_phonebook_page_"):
                handler = self._handle_admin_phonebook_page
            elif data.startswith("admin_phonebook_detail_"):
                handler = self._handle_admin_phonebook_detail
            elif data.startswith("admin_loan_approve_"):
                handler = self._handle_admin_loan_approve
            elif data.startswith("admin_loan_reject_"):
                handler = self._handle_admin_loan_reject
            elif data.startswith("admin_loan_page_"):
                handler = self._handle_admin_loan_page
            elif data.startswith("admin_qard_panel"):
                handler = self._handle_admin_qard_panel
            elif data.startswith("admin_promo_panel"):
                handler = self._handle_admin_promo_panel
            elif data.startswith("admin_create_promo"):
                handler = self._handle_admin_create_promo
            elif data.startswith("admin_approve_qard_"):
                handler = self._handle_admin_approve_qard
            elif data.startswith("admin_tickets_page_"):
                handler = self._handle_admin_tickets_page
            elif data.startswith("admin_view_ticket_"):
                handler = self._handle_admin_view_ticket
            elif data.startswith("admin_answer_ticket_"):
                handler = self._handle_admin_answer_ticket
            elif data.startswith("admin_close_ticket_"):
                handler = self._handle_admin_close_ticket
            elif data.startswith("admin_create_poll"):
                handler = self._handle_admin_create_poll
            elif data.startswith("admin_sale_set_"):
                handler = self._handle_admin_sale_set
            elif data.startswith("sale_select_"):
                handler = self._handle_sale_select
            elif data.startswith("admin_sale_reset"):
                handler = self._handle_admin_sale_reset
            elif data.startswith("admin_news"):
                handler = self._handle_admin_news
            elif data.startswith("admin_delete_news"):
                handler = self._handle_admin_delete_news
            elif data.startswith("admin_delnews_"):
                handler = self._handle_admin_delnews
            elif data.startswith("admin_delnews_page_"):
                handler = self._handle_admin_delnews_page
            elif data.startswith("admin_modify_player"):
                handler = self._handle_admin_modify_player
            elif data.startswith("admin_set_gold_"):
                handler = self._handle_admin_set_gold
            elif data.startswith("admin_set_food_"):
                handler = self._handle_admin_set_food
            elif data.startswith("admin_set_rep_"):
                handler = self._handle_admin_set_rep
            elif data.startswith("admin_set_xp_"):
                handler = self._handle_admin_set_xp
            elif data.startswith("admin_set_units_"):
                handler = self._handle_admin_set_units
            elif data.startswith("admin_set_buildings_"):
                handler = self._handle_admin_set_buildings
            elif data.startswith("admin_set_equipment_"):
                handler = self._handle_admin_set_equipment
            elif data.startswith("admin_modify_unit_"):
                handler = self._handle_admin_modify_unit
            elif data.startswith("admin_rename_player"):
                handler = self._handle_admin_rename_player
            elif data.startswith("admin_ban"):
                handler = self._handle_admin_ban
            elif data.startswith("admin_unban"):
                handler = self._handle_admin_unban
            elif data.startswith("admin_delete_player"):
                handler = self._handle_admin_delete_player
            elif data.startswith("admin_add_spy"):
                handler = self._handle_admin_add_spy
            elif data.startswith("admin_ally_rename_"):
                handler = self._handle_admin_ally_rename
            elif data.startswith("admin_ally_chleader_"):
                handler = self._handle_admin_ally_chleader
            elif data.startswith("admin_ally_members_"):
                handler = self._handle_admin_ally_members
            elif data.startswith("admin_ally_kick_"):
                handler = self._handle_admin_ally_kick
            elif data.startswith("admin_ally_delete_"):
                handler = self._handle_admin_ally_delete
            elif data.startswith("admin_ally_page_"):
                handler = self._handle_admin_ally_page
            elif data.startswith("admin_ally_manage_"):
                handler = self._handle_admin_ally_manage
            elif data.startswith("alliance_members_"):
                handler = self._handle_alliance_members
            elif data.startswith("alliance_back_"):
                handler = self._handle_alliance_back
            elif data.startswith("alliance_chat_"):
                handler = self._handle_alliance_chat
            elif data.startswith("alliance_deposit_gold_"):
                handler = self._handle_alliance_deposit_gold
            elif data.startswith("alliance_deposit_food_"):
                handler = self._handle_alliance_deposit_food
            elif data.startswith("alliance_invite_"):
                handler = self._handle_alliance_invite
            elif data.startswith("alliance_war_"):
                handler = self._handle_alliance_war
            elif data.startswith("alliance_roles_"):
                handler = self._handle_alliance_roles
            elif data.startswith("alliance_description_"):
                handler = self._handle_alliance_description
            elif data.startswith("alliance_emblem_"):
                handler = self._handle_alliance_emblem
            elif data.startswith("alliance_leave_"):
                handler = self._handle_alliance_leave
            elif data.startswith("alliance_requests_"):
                handler = self._handle_alliance_requests
            elif data.startswith("alliance_join_"):
                handler = self._handle_alliance_join
            elif data.startswith("alliance_approve_"):
                handler = self._handle_alliance_approve
            elif data.startswith("alliance_reject_"):
                handler = self._handle_alliance_reject
            elif data.startswith("alliance_search_page_"):
                handler = self._handle_alliance_search_page
            elif data.startswith("daily_sale_buy_"):
                handler = self._handle_daily_sale_buy
            elif data.startswith("alliance_logs_"):
                handler = self._handle_alliance_logs

        if handler:
            try:
                result = handler(user_id, data, cid, chat_id, msg_id)
                if result and isinstance(result, dict):
                    self.edit_message(chat_id, msg_id, result["text"], result["reply_markup"])
                self.answer_callback(cid)
            except Exception as e:
                log_error(f"Callback handler error: {e}")
                self.answer_callback(cid, "❌ خطای داخلی", True)
        else:
            self.answer_callback(cid)

    # ==================== هندلرهای باقیمانده ====================
    def _handle_shop_package(self, user_id, data, cid, chat_id, msg_id):
        package_id = data.replace("shop_package_", "")
        self.shop_package_detail(user_id, package_id)
        self.answer_callback(cid)

    def _handle_help(self, user_id, data, cid, chat_id, msg_id):
        help_type = data.replace("help_", "")
        if help_type == "basics":
            return self.help_basics_menu(user_id)
        elif help_type == "army":
            return self.help_army_menu(user_id)
        elif help_type == "buildings":
            return self.help_buildings_menu(user_id)
        elif help_type == "honor":
            return self.help_honor_menu(user_id)
        elif help_type == "diplomacy":
            return self.help_diplomacy_menu(user_id)
        elif help_type == "bank":
            return self.help_bank_menu(user_id)
        elif help_type == "other":
            return self.help_other_menu(user_id)
        return self.menu_help(user_id)

    def _handle_faq_answer(self, user_id, data, cid, chat_id, msg_id):
        faq_id = int(data.split("_")[2])
        self.faq_answer(user_id, faq_id)
        self.answer_callback(cid)

    def _handle_ticket_cat(self, user_id, data, cid, chat_id, msg_id):
        category = data.replace("ticket_cat_", "")
        cat_map = {"bug": "🐛 گزارش باگ", "financial": "💰 مشکل مالی", "user": "👥 مشکل کاربری", "guide": "📝 سوال و راهنمایی", "suggestion": "📢 پیشنهاد و ایده"}
        priority = self.get_priority_from_category(category)
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.NEW_TICKET, "step": "title", "category": category, "category_name": cat_map.get(category, "نامشخص"), "priority": priority, "cancelable": True}
        save_data()
        self.send_message(user_id, f"🎫 *تیکت جدید - {cat_map.get(category, 'نامشخص')}*\n⚡ اولویت: {priority['emoji']} {priority['name']} (پاسخ در {priority['hours']} ساعت)\n\nعنوان تیکت را وارد کنید (حداکثر ۵۰ کاراکتر):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
        self.answer_callback(cid)

    def _handle_view_ticket(self, user_id, data, cid, chat_id, msg_id):
        ticket_id = data.split("_")[2]
        self.view_ticket_detail(user_id, ticket_id)
        self.answer_callback(cid)

    def _handle_close_ticket(self, user_id, data, cid, chat_id, msg_id):
        ticket_id = data.split("_")[2]
        for t in game_state.get("tickets", []):
            if t["id"] == ticket_id and t["user_id"] == str(user_id):
                t["status"] = "closed"
                t["closed_time"] = time.time()
                save_data()
                self.answer_callback(cid, "✅ تیکت بسته شد")
                self.view_ticket_detail(user_id, ticket_id)
                return
        self.answer_callback(cid, "❌ تیکت یافت نشد", True)

    def _handle_rate_ticket(self, user_id, data, cid, chat_id, msg_id):
        ticket_id = data.split("_")[2]
        self.rate_ticket_menu(user_id, ticket_id)
        self.answer_callback(cid)

    def _handle_my_tickets_page(self, user_id, data, cid, chat_id, msg_id):
        page = int(data.split("_")[3])
        return self.my_tickets_menu(user_id, page)

    def _handle_news_page(self, user_id, data, cid, chat_id, msg_id):
        page = int(data.split("_")[2])
        return self.menu_news(user_id, page)

    def _handle_bulk_train(self, user_id, data, cid, chat_id, msg_id):
        unit = data.replace("bulk_train_", "")
        p = game_state["players"][str(user_id)]
        rep = p.get("reputation", 0)
        rank = get_player_rank(user_id)
        training_discount = 0
        if rank >= 2:
            training_discount = 5
        if rank >= 5:
            training_discount = 10
        if rank >= 11:
            training_discount = 15
        if rank >= 17:
            training_discount = 20
        base_price = PRICES.get(unit, 0)
        discounted_price = get_discounted_price(base_price, rep)
        final_price = int(discounted_price * (100 - training_discount) / 100)
        food_cost = FOOD_TRAIN_COST.get(unit, 0)
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.BULK_TRAIN, "unit": unit, "price": final_price, "food_cost": food_cost, "cancelable": True}
        save_data()
        discount_text = f" (تخفیف درجه {training_discount}٪ + تخفیف اعتبار {get_reputation_discount(rep)}٪)" if training_discount > 0 else ""
        self.send_message(user_id, f"🔢 چند {ITEM_NAMES_FA.get(unit, unit)}؟{discount_text}\n💰 {final_price} طلا | 🍞 {food_cost} غذا\n💎 طلا: {p['gold']} | 🌾 غذا: {p['food']}", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "menu_army"}]]})
        self.answer_callback(cid)

    def _handle_bulk_buy(self, user_id, data, cid, chat_id, msg_id):
        equip = data.replace("bulk_buy_", "")
        p = game_state["players"][str(user_id)]
        rep = p.get("reputation", 0)
        price = get_discounted_price(PRICES.get(equip, 0), rep)
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.BULK_BUY, "equip": equip, "price": price, "cancelable": True}
        save_data()
        back = "equipment_offensive" if equip in ["sword", "lance", "longbow", "siege_tower", "war_drum"] else "equipment_defensive"
        self.send_message(user_id, f"🔢 چند {ITEM_NAMES_FA.get(equip, equip)}؟ (💰 {price} طلا)", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": back}]]})
        self.answer_callback(cid)

    def _handle_bulk_build(self, user_id, data, cid, chat_id, msg_id):
        bld = data.replace("bulk_build_", "")
        p = game_state["players"][str(user_id)]
        rep = p.get("reputation", 0)
        if bld in ["gold_mine", "oil_rig", "trade_post"]:
            price = get_discounted_price(get_building_price(user_id, bld), rep)
        else:
            price = get_discounted_price(PRICES.get(bld, 0), rep)
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.BULK_BUILD, "bld": bld, "price": price, "cancelable": True}
        save_data()
        self.send_message(user_id, f"🔢 چند {ITEM_NAMES_FA.get(bld, bld)}؟ (💰 {price} طلا)", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "menu_build"}]]})
        self.answer_callback(cid)

    def _handle_equipment_offensive(self, user_id, data, cid, chat_id, msg_id):
        return self.equipment_offensive_menu(user_id)

    def _handle_equipment_defensive(self, user_id, data, cid, chat_id, msg_id):
        return self.equipment_defensive_menu(user_id)

    def _handle_attack_select(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[2]
        return self.attack_select_menu(user_id, target_id)

    def _handle_attack_set(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        target_id = parts[2]
        unit = parts[3]
        wait_key = f"attack_{user_id}_{target_id}"
        if wait_key not in game_state["waiting_for"]:
            game_state["waiting_for"][wait_key] = {"selected": {}, "cancelable": True}
        game_state["waiting_for"][wait_key]["selected"][unit] = game_state["waiting_for"][wait_key].get("selected", {}).get(unit, 0) + 1
        save_data()
        self.answer_callback(cid, f"✅ {ITEM_NAMES_FA.get(unit, unit)} اضافه شد")

    def _handle_attack_confirm(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[2]
        wait_key = f"attack_{user_id}_{target_id}"
        if wait_key not in game_state["waiting_for"]:
            self.answer_callback(cid, "❌ خطا", True)
            return
        selected_units = game_state["waiting_for"][wait_key].get("selected", {})
        if not selected_units:
            self.answer_callback(cid, "❌ هیچ نیرویی انتخاب نشده", True)
            return
        del game_state["waiting_for"][wait_key]
        save_data()
        winner, att_power, def_power, gold_loot, food_loot = self.execute_attack(str(user_id), target_id, selected_units)
        self.answer_callback(cid, "✅ حمله انجام شد")

    def _handle_spy_select(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[2]
        p = game_state["players"][str(user_id)]
        if p.get("spy_quota", 0) > 0:
            p["spy_quota"] -= 1
            save_data()
            self.send_message(user_id, self.get_spy_info(target_id))
            self.answer_callback(cid, "✅")
        else:
            self.send_message(user_id, "💳 سهمیه جاسوسی نداری! از منوی خرید اقدام کن.")
            self.answer_callback(cid, "💰 نیاز به خرید")

    def _handle_poll_vote(self, user_id, data, cid, chat_id, msg_id):
        try:
            parts = data.split("_")
            poll_id = parts[2]
            option_index = int(parts[3])
            
            for poll in game_state.get("polls", []):
                if poll["id"] == poll_id:
                    if not poll.get("active", True):
                        self.answer_callback(cid, "❌ این نظرسنجی فعال نیست!", True)
                        return
                    if time.time() > poll.get("end_time", 0):
                        self.answer_callback(cid, "⏳ زمان نظرسنجی تمام شده!", True)
                        return
                    if str(user_id) in poll.get("voters", []):
                        self.answer_callback(cid, "❌ شما قبلاً رای داده‌اید!", True)
                        return
                    
                    poll.setdefault("voters", []).append(str(user_id))
                    poll.setdefault("votes", {})[str(option_index)] = poll.get("votes", {}).get(str(option_index), 0) + 1
                    save_data()
                    
                    self.answer_callback(cid, "✅ رای شما با موفقیت ثبت شد!")
                    
                    txt = self.get_polls_text(user_id)
                    kb = self.get_polls_keyboard(user_id)
                    self.edit_message(chat_id, msg_id, txt, kb)
                    return
            
            self.answer_callback(cid, "❌ نظرسنجی یافت نشد!", True)
        except Exception as e:
            log_error(f"poll_vote error: {e}")
            self.answer_callback(cid, "❌ خطا در ثبت رای!", True)

    def _handle_daily_sale_buy(self, user_id, data, cid, chat_id, msg_id):
        item_id = data.split("_")[3]
        sale_items = game_state.get("daily_sale", {})
        item = sale_items.get(item_id)
        if not item:
            self.answer_callback(cid, "❌ آیتم یافت نشد", True)
            return
        user_purchases = game_state.get("daily_sale_used", {}).get(str(user_id), {}).get(item_id, 0)
        if user_purchases >= item["max_per_user"]:
            self.answer_callback(cid, "❌ سهمیه‌ات تموم شده", True)
            return
        p = game_state["players"][str(user_id)]
        if p["gold"] < item["price"]:
            self.answer_callback(cid, "❌ طلا کافی نیست", True)
            return
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.DAILY_SALE, "item_id": item_id, "cancelable": True}
        save_data()
        remaining = item["max_per_user"] - user_purchases
        self.send_message(user_id, f"🔢 چندتا می‌خوای بخری؟ (حداکثر {remaining})", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "daily_sale_menu"}]]})
        self.answer_callback(cid)

    # ==================== هندلرهای اتحاد ====================
    def _handle_alliance_members(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        return self.alliance_members_menu(user_id, aid)

    def _handle_alliance_back(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        return self.alliance_back(user_id, aid)

    def _handle_alliance_chat(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        return self.alliance_chat_menu(user_id, aid)

    def _handle_alliance_deposit_gold(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[3]
        self.alliance_deposit_gold(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_deposit_food(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[3]
        self.alliance_deposit_food(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_invite(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_invite(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_war(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_war(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_roles(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_roles(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_description(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_description(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_emblem(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_emblem(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_leave(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_leave(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_requests(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_requests_panel(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_join(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_join(user_id, aid)
        self.answer_callback(cid)

    def _handle_alliance_approve(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        aid = parts[2]
        target_id = parts[3]
        self.alliance_approve_request(user_id, aid, target_id)
        self.answer_callback(cid)

    def _handle_alliance_reject(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        aid = parts[2]
        target_id = parts[3]
        self.alliance_reject_request(user_id, aid, target_id)
        self.answer_callback(cid)

    def _handle_alliance_search_page(self, user_id, data, cid, chat_id, msg_id):
        page = int(data.split("_")[3])
        self.alliance_search_page(user_id, page)
        self.answer_callback(cid)

    def _handle_alliance_logs(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[2]
        self.alliance_logs(user_id, aid)
        self.answer_callback(cid)

    # ==================== هندلرهای مدیریت (ادمین) برای بانک ====================
    def _handle_admin_phonebook_page(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        page = int(parts[3])
        search = parts[4] if len(parts) > 4 else ""
        menu = self.admin_phonebook_menu(user_id, page, search)
        if menu:
            self.edit_message(chat_id, msg_id, menu["text"], menu["reply_markup"])
        self.answer_callback(cid)

    def _handle_admin_phonebook_detail(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        target_id = parts[3]
        page = int(parts[4])
        search = parts[5] if len(parts) > 5 else ""
        self.admin_phonebook_detail(user_id, target_id, page, search)
        self.answer_callback(cid)

    def _handle_admin_loan_approve(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        loan_id = parts[3]
        page = int(parts[4])
        for loan in game_state.get("loan_requests", []):
            if loan["id"] == loan_id and not loan.get("processed", False):
                loan["processed"] = True
                game_state.setdefault("active_loans", {})[loan_id] = loan
                player = game_state["players"].get(loan["player_id"])
                if player:
                    player["gold"] += loan["amount"]
                    safe_send(int(loan["player_id"]), f"🏦 *وام شما تأیید شد!*\n💰 {loan['amount']} طلا به حسابت اضافه شد.\n💸 باید تا ۷ روز دیگر {loan['amount_due']} طلا بازپرداخت کنی.")
                save_data()
                self.answer_callback(cid, "✅ وام تأیید شد")
                self.admin_loans_panel(user_id, page)
                return
        self.answer_callback(cid, "❌ وام یافت نشد", True)

    def _handle_admin_loan_reject(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        loan_id = parts[3]
        page = int(parts[4])
        for loan in game_state.get("loan_requests", []):
            if loan["id"] == loan_id and not loan.get("processed", False):
                loan["processed"] = True
                save_data()
                safe_send(int(loan["player_id"]), f"❌ وام شما رد شد.")
                self.answer_callback(cid, "❌ وام رد شد")
                self.admin_loans_panel(user_id, page)
                return
        self.answer_callback(cid, "❌ وام یافت نشد", True)

    def _handle_admin_loan_page(self, user_id, data, cid, chat_id, msg_id):
        page = int(data.split("_")[3])
        self.admin_loans_panel(user_id, page)
        self.answer_callback(cid)

    def _handle_admin_qard_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_qard_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_promo_panel(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        self.admin_promo_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_create_promo(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.PROMO_CODE_CREATE, "step": "discount", "cancelable": True}
        save_data()
        self.send_message(user_id, "🏷️ چند درصد تخفیف؟ (عدد وارد کنید):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_promo_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_approve_qard(self, user_id, data, cid, chat_id, msg_id):
        if user_id != ADMIN_ID:
            self.answer_callback(cid, "⛔️ دسترسی نداری", True)
            return
        request_id = data.replace("admin_approve_qard_", "")
        self.approve_qard_request(user_id, request_id)
        self.admin_qard_panel(user_id)
        self.answer_callback(cid)

    def _handle_admin_tickets_page(self, user_id, data, cid, chat_id, msg_id):
        page = int(data.split("_")[3])
        self.admin_tickets_panel(user_id, page)
        self.answer_callback(cid)

    def _handle_admin_view_ticket(self, user_id, data, cid, chat_id, msg_id):
        ticket_id = data.split("_")[3]
        self.admin_ticket_detail(user_id, ticket_id)
        self.answer_callback(cid)

    def _handle_admin_answer_ticket(self, user_id, data, cid, chat_id, msg_id):
        ticket_id = data.split("_")[3]
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_ANSWER_TICKET, "ticket_id": ticket_id, "cancelable": True}
        save_data()
        self.send_message(user_id, "✏️ پاسخ خود را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_tickets_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_close_ticket(self, user_id, data, cid, chat_id, msg_id):
        ticket_id = data.split("_")[3]
        for t in game_state.get("tickets", []):
            if t["id"] == ticket_id:
                t["status"] = "closed"
                t["closed_time"] = time.time()
                save_data()
                self.answer_callback(cid, "✅ تیکت بسته شد")
                self.admin_ticket_detail(user_id, ticket_id)
                return
        self.answer_callback(cid, "❌ تیکت یافت نشد", True)

    def _handle_admin_create_poll(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_CREATE_POLL, "step": "question", "options": [], "cancelable": True}
        save_data()
        self.send_message(user_id, "📊 سوال نظرسنجی را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_polls_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_sale_set(self, user_id, data, cid, chat_id, msg_id):
        item_num = data.split("_")[3]
        promo_code_creation[str(user_id)] = {"type": "sale", "step": "select_item", "item_num": item_num}
        kb = [
            [{"text": "💰 طلا", "callback_data": "sale_select_gold"}, {"text": "🌾 غذا", "callback_data": "sale_select_food"}],
            [{"text": "🎖️ سرباز", "callback_data": "sale_select_vikings"}, {"text": "🔫 کماندو", "callback_data": "sale_select_knights"}],
            [{"text": "🎯 تک‌تیرانداز", "callback_data": "sale_select_archers"}, {"text": "💣 توپخانه", "callback_data": "sale_select_catapult"}],
            [{"text": "🛡️ تانک", "callback_data": "sale_select_war_elephant"}, {"text": "💉 پزشک رزمی", "callback_data": "sale_select_alchemist"}],
            [{"text": "⛽ مخزن سوخت", "callback_data": "sale_select_gold_mine"}, {"text": "🛢️ پالایشگاه", "callback_data": "sale_select_oil_rig"}],
            [{"text": "🚢 بندر", "callback_data": "sale_select_trade_post"}, {"text": "🔫 مسلسل", "callback_data": "sale_select_sword"}],
            [{"text": "🚀 موشک‌انداز", "callback_data": "sale_select_lance"}, {"text": "🥷 لباس استتار", "callback_data": "sale_select_armor"}],
            [{"text": "🛡️ سیم خاردار", "callback_data": "sale_select_wall"}, {"text": "🗼 برج دیده‌بانی", "callback_data": "sale_select_tower"}],
            [{"text": "💥 میدان مین", "callback_data": "sale_select_moat"}, {"text": "🏛️ پادگان نظامی", "callback_data": "sale_select_barracks"}],
            [{"text": "❌ لغو", "callback_data": "admin_sale_panel"}]
        ]
        self.send_message(user_id, "🎯 آیتم حراجی را انتخاب کنید:", {"inline_keyboard": kb})
        self.answer_callback(cid)

    def _handle_sale_select(self, user_id, data, cid, chat_id, msg_id):
        item = data[len("sale_select_"):]
        if str(user_id) not in promo_code_creation:
            self.answer_callback(cid, "❌ خطا", True)
            return
        promo_code_creation[str(user_id)]["selected_item"] = item
        promo_code_creation[str(user_id)]["step"] = "enter_price"
        original_price = PRICES.get(item, 0)
        self.send_message(user_id, f"💰 قیمت با تخفیف (قیمت اصلی: {original_price} طلا):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_sale_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_sale_reset(self, user_id, data, cid, chat_id, msg_id):
        game_state["daily_sale"] = {}
        game_state["daily_sale_used"] = {}
        save_data()
        self.answer_callback(cid, "✅ حراجی ریست شد")
        self.admin_sale_panel(user_id)

    def _handle_admin_news(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_NEWS, "step": "title", "cancelable": True}
        save_data()
        self.send_message(user_id, "📰 عنوان خبر را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
        self.answer_callback(cid)

    def _handle_admin_delete_news(self, user_id, data, cid, chat_id, msg_id):
        self.admin_delete_news_menu(user_id)
        self.answer_callback(cid)

    def _handle_admin_delnews(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        news_id = parts[2]
        page = int(parts[3])
        game_state["news"] = [n for n in game_state.get("news", []) if n["id"] != news_id]
        save_data()
        self.answer_callback(cid, "✅ خبر حذف شد")
        self.admin_delete_news_menu(user_id, page)

    def _handle_admin_delnews_page(self, user_id, data, cid, chat_id, msg_id):
        page = int(data.split("_")[3])
        self.admin_delete_news_menu(user_id, page)
        self.answer_callback(cid)

    def _handle_admin_modify_player(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_MODIFY, "step": "target", "cancelable": True}
        save_data()
        self.send_message(user_id, "✏️ نام پایگاه بازیکن مورد نظر را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_set_gold(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[3]
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_MODIFY, "target_id": target_id, "field": "gold", "step": "value", "cancelable": True}
        save_data()
        self.send_message(user_id, f"💰 مقدار جدید طلا برای {game_state['players'][target_id]['kingdom_name']}:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_set_food(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[3]
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_MODIFY, "target_id": target_id, "field": "food", "step": "value", "cancelable": True}
        save_data()
        self.send_message(user_id, f"🌾 مقدار جدید غذا برای {game_state['players'][target_id]['kingdom_name']}:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_set_rep(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[3]
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_MODIFY, "target_id": target_id, "field": "reputation", "step": "value", "cancelable": True}
        save_data()
        self.send_message(user_id, f"⭐ مقدار جدید اعتبار برای {game_state['players'][target_id]['kingdom_name']}:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_set_xp(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[3]
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_MODIFY, "target_id": target_id, "field": "xp", "step": "value", "cancelable": True}
        save_data()
        self.send_message(user_id, f"📊 مقدار جدید XP برای {game_state['players'][target_id]['kingdom_name']}:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_set_units(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[3]
        items = list(UNIT_POWER.keys())
        kb = [[{"text": f"{ITEM_NAMES_FA.get(item, item)} (فعلی: {game_state['players'][target_id].get(item, 0)})", "callback_data": f"admin_modify_unit_{target_id}_{item}"}] for item in items]
        kb.append([{"text": "🔙 بازگشت", "callback_data": "admin_players_panel"}])
        self.send_message(user_id, f"⚔️ انتخاب واحد برای ویرایش {game_state['players'][target_id]['kingdom_name']}:", {"inline_keyboard": kb})
        self.answer_callback(cid)

    def _handle_admin_set_buildings(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[3]
        items = ["house", "farm", "workshop", "hospital", "tavern", "market", "barracks", "gold_mine", "oil_rig", "trade_post"]
        kb = [[{"text": f"{ITEM_NAMES_FA.get(item, item)} (فعلی: {game_state['players'][target_id].get(item, 0)})", "callback_data": f"admin_modify_unit_{target_id}_{item}"}] for item in items]
        kb.append([{"text": "🔙 بازگشت", "callback_data": "admin_players_panel"}])
        self.send_message(user_id, f"🏗️ انتخاب ساختمان برای ویرایش {game_state['players'][target_id]['kingdom_name']}:", {"inline_keyboard": kb})
        self.answer_callback(cid)

    def _handle_admin_set_equipment(self, user_id, data, cid, chat_id, msg_id):
        target_id = data.split("_")[3]
        items = ["sword", "lance", "longbow", "siege_tower", "war_drum", "shield", "armor", "wall", "tower", "moat"]
        kb = [[{"text": f"{ITEM_NAMES_FA.get(item, item)} (فعلی: {game_state['players'][target_id].get(item, 0)})", "callback_data": f"admin_modify_unit_{target_id}_{item}"}] for item in items]
        kb.append([{"text": "🔙 بازگشت", "callback_data": "admin_players_panel"}])
        self.send_message(user_id, f"🛡️ انتخاب تجهیزات برای ویرایش {game_state['players'][target_id]['kingdom_name']}:", {"inline_keyboard": kb})
        self.answer_callback(cid)

    def _handle_admin_modify_unit(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        target_id = parts[3]
        field = parts[4]
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_MODIFY, "target_id": target_id, "field": field, "step": "value", "cancelable": True}
        save_data()
        self.send_message(user_id, f"🔢 مقدار جدید {ITEM_NAMES_FA.get(field, field)} برای {game_state['players'][target_id]['kingdom_name']}:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_rename_player(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_RENAME, "step": "target", "cancelable": True}
        save_data()
        self.send_message(user_id, "📝 نام پایگاه بازیکن مورد نظر را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_ban(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_BAN, "step": "target", "cancelable": True}
        save_data()
        self.send_message(user_id, "🚫 نام پایگاه برای بن کردن:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_unban(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_UNBAN, "step": "target", "cancelable": True}
        save_data()
        self.send_message(user_id, "🔓 نام پایگاه برای رفع بن:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_delete_player(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_DELETE, "step": "target", "cancelable": True}
        save_data()
        self.send_message(user_id, "💀 نام پایگاه برای حذف:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_add_spy(self, user_id, data, cid, chat_id, msg_id):
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_ADD_SPY, "step": "target", "cancelable": True}
        save_data()
        self.send_message(user_id, "🕵️ نام پایگاه برای افزودن سهمیه جاسوسی:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
        self.answer_callback(cid)

    def _handle_admin_ally_rename(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[3]
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ALLIANCE_RENAME, "aid": aid, "cancelable": True}
        save_data()
        self.send_message(user_id, "✏️ نام جدید اتحاد:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": f"admin_ally_manage_{aid}_0"}]]})
        self.answer_callback(cid)

    def _handle_admin_ally_chleader(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[3]
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ALLIANCE_CHLEADER, "aid": aid, "cancelable": True}
        save_data()
        self.send_message(user_id, "👑 نام کشور عضو برای رهبری جدید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": f"admin_ally_manage_{aid}_0"}]]})
        self.answer_callback(cid)

    def _handle_admin_ally_members(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[3]
        self.admin_alliance_members_menu(user_id, aid)
        self.answer_callback(cid)

    def _handle_admin_ally_kick(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        aid = parts[3]
        member_id = parts[4]
        if aid in game_state["alliances"] and member_id in game_state["alliances"][aid]["members"]:
            game_state["alliances"][aid]["members"].remove(member_id)
            if member_id in game_state["alliances"][aid].get("member_roles", {}):
                del game_state["alliances"][aid]["member_roles"][member_id]
            add_alliance_log(aid, "kick", str(user_id), game_state["players"].get(member_id, {}).get("kingdom_name", "?"))
            save_data()
            safe_send(int(member_id), f"🚫 شما از اتحاد اخراج شدید.")
            self.answer_callback(cid, "✅ عضو اخراج شد")
        self.admin_alliance_members_menu(user_id, aid)

    def _handle_admin_ally_delete(self, user_id, data, cid, chat_id, msg_id):
        aid = data.split("_")[3]
        if aid in game_state["alliances"]:
            for m in game_state["alliances"][aid]["members"]:
                safe_send(int(m), f"⚠️ اتحاد منحل شد.")
            del game_state["alliances"][aid]
            save_data()
            self.answer_callback(cid, "✅ اتحاد حذف شد")
        self.admin_manage_alliances_menu(user_id)

    def _handle_admin_ally_page(self, user_id, data, cid, chat_id, msg_id):
        page = int(data.split("_")[3])
        self.admin_manage_alliances_menu(user_id, page)
        self.answer_callback(cid)

    def _handle_admin_ally_manage(self, user_id, data, cid, chat_id, msg_id):
        parts = data.split("_")
        aid = parts[3]
        page = int(parts[4]) if len(parts) > 4 else 0
        self.admin_alliance_detail_menu(user_id, aid)
        self.answer_callback(cid)

    def admin_broadcast(self, user_id):
        if user_id != ADMIN_ID:
            return
        game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_BROADCAST, "cancelable": True}
        save_data()
        self.send_message(user_id, "🌐 متن پیام همگانی را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})

    def admin_phonebook_menu(self, user_id, page=0, search=""):
        if user_id != ADMIN_ID:
            return
        cache = self.get_cached_phonebook()
        players = cache.get("players", [])
        total = cache.get("total", 0)
        
        if search:
            players = [(pid, p) for pid, p in players if search.lower() in p["kingdom_name"].lower()]
            total = len(players)
        
        pages = max(1, math.ceil(total / PLAYERS_PER_PAGE))
        page = max(0, min(page, pages - 1))
        page_players = players[page * PLAYERS_PER_PAGE:(page + 1) * PLAYERS_PER_PAGE]
        
        txt = f"📞 *دفترچه تلفن*\n🔍 {search or 'همه'}\n📄 صفحه {page + 1}/{pages}\n━━━━━━━━━━━━━━━━\n"
        for pid, p in page_players:
            rank = get_player_rank(pid)
            rank_data = COMMANDER_RANKS[rank]
            power = calculate_power(p) + calculate_defense_power(p)[0]
            txt += f"{rank_data['emoji']} {p['kingdom_name']} | 💰 {p['gold']:,} | ⚔️ {power:,}\n"
        kb = [[{"text": f"👤 {p['kingdom_name']}", "callback_data": f"admin_phonebook_detail_{pid}_{page}_{search}"}] for pid, p in page_players]
        nav = []
        if page > 0:
            nav.append({"text": "⬅️ قبلی", "callback_data": f"admin_phonebook_page_{page - 1}_{search}"})
        if page < pages - 1:
            nav.append({"text": "بعدی ➡️", "callback_data": f"admin_phonebook_page_{page + 1}_{search}"})
        if nav:
            kb.append(nav)
        kb.append([{"text": "🔍 جستجو", "callback_data": "admin_phonebook_search"}, {"text": "🔙 بازگشت", "callback_data": "menu_admin"}])
        return {"text": txt, "reply_markup": {"inline_keyboard": kb}}

    def admin_phonebook_detail(self, user_id, target_id, page=0, search=""):
        if user_id != ADMIN_ID:
            return
        p = game_state["players"].get(target_id)
        if not p:
            self.send_message(user_id, "❌ بازیکن یافت نشد.")
            return
        rank = get_player_rank(target_id)
        rank_data = COMMANDER_RANKS[rank]
        xp = game_state.get("player_rank_xp", {}).get(target_id, 0)
        power = calculate_power(p)
        defe, _ = calculate_defense_power(p)
        daily_attacks = game_state.get("daily_attacks", {}).get(target_id, 0)
        achievements = game_state.get("player_achievements", {}).get(target_id, {})
        ach_count = sum(1 for v in achievements.values() if v)
        income_gold, income_food = calculate_income(p)
        reg_time = p.get("registration_time", 0)
        reg_str = datetime.fromtimestamp(reg_time).strftime('%Y/%m/%d %H:%M') if reg_time else "نامشخص"
        loan_defaults = p.get("loan_defaults", 0)
        rebirth_count = p.get("rebirth_count", 0)
        txt = (f"👤 *{p['kingdom_name']}*\n{rank_data['emoji']} {rank_data['name']}\n━━━━━━━━━━━━━━━━\n"
               f"🆔 {target_id}\n💰 طلا: {p['gold']:,}\n🌾 غذا: {p['food']:,}\n👥 جمعیت: {p['population']:,}\n"
               f"⚔️ قدرت: {power:,}\n🛡️ دفاع: {defe:,}\n😊 روحیه: {p['happiness']}%\n⭐ اعتبار: {p.get('reputation', 0)}\n"
               f"📊 XP: {xp:,}\n📈 درآمد: +{income_gold} طلا, +{income_food} غذا\n"
               f"⚔️ حملات امروز: {daily_attacks}/{MAX_ATTACKS_PER_DAY}\n🏆 دستاوردها: {ach_count}/20\n"
               f"📅 ثبت‌نام: {reg_str}\n🚫 تعداد نکول وام: {loan_defaults}\n🔥 تعداد ریست: {rebirth_count}\n━━━━━━━━━━━━━━━━\n"
               f"🪖 پناهگاه: {p.get('house', 0)} | 🍞 جیره‌گاه: {p.get('farm', 0)} | ⛽ مخزن سوخت: {p.get('gold_mine', 0)}\n"
               f"🛢️ پالایشگاه: {p.get('oil_rig', 0)} | 🚢 بندر: {p.get('trade_post', 0)} | 🏛️ پادگان نظامی: {p.get('barracks', 0)}\n"
               f"🏥 بیمارستان صحرایی: {p.get('hospital', 0)} | 🍻 باشگاه افسران: {p.get('tavern', 0)} | 📦 انبار تسلیحات: {p.get('market', 0)}\n🏭 کارخانه اسلحه: {p.get('workshop', 0)}")
        kb = [[{"text": "🔙 بازگشت", "callback_data": f"admin_phonebook_page_{page}_{search}"}]]
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_loans_panel(self, user_id, page=0):
        if user_id != ADMIN_ID:
            return
        loans = [l for l in game_state.get("loan_requests", []) if not l.get("processed", False)]
        total = len(loans)
        pages = max(1, math.ceil(total / 5))
        page = max(0, min(page, pages - 1))
        page_loans = loans[page * 5:(page + 1) * 5]
        if not loans:
            self.send_message(user_id, "🏦 هیچ درخواست وامی در انتظار نیست.")
            return
        txt = f"🏦 *درخواست‌های وام* (صفحه {page + 1}/{pages})\n"
        for loan in page_loans:
            p = game_state["players"].get(loan["player_id"], {})
            txt += f"\n👤 {p.get('kingdom_name', '?')}\n💰 مبلغ: {loan['amount']:,} طلا\n📅 بازپرداخت: {loan['amount_due']:,} طلا\n📆 موعد: {datetime.fromtimestamp(loan['due_date']).strftime('%Y/%m/%d')}"
        kb = []
        for loan in page_loans:
            p = game_state["players"].get(loan["player_id"], {})
            kb.append([{"text": f"✅ تأیید {p.get('kingdom_name', '?')}", "callback_data": f"admin_loan_approve_{loan['id']}_{page}"}])
            kb.append([{"text": f"❌ رد {p.get('kingdom_name', '?')}", "callback_data": f"admin_loan_reject_{loan['id']}_{page}"}])
        nav = []
        if page > 0:
            nav.append({"text": "⬅️ قبلی", "callback_data": f"admin_loan_page_{page - 1}"})
        if page < pages - 1:
            nav.append({"text": "بعدی ➡️", "callback_data": f"admin_loan_page_{page + 1}"})
        if nav:
            kb.append(nav)
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_admin"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_tickets_panel(self, user_id, page=0):
        if user_id != ADMIN_ID:
            return
        tickets = [t for t in game_state.get("tickets", []) if t["status"] in ["open", "answered", "rated"]]
        tickets.sort(key=lambda x: x["time"], reverse=True)
        if not tickets:
            self.send_message(user_id, "🎫 هیچ تیکتی وجود ندارد.")
            return
        total = len(tickets)
        pages = max(1, math.ceil(total / 5))
        page = max(0, min(page, pages - 1))
        page_tickets = tickets[page * 5:(page + 1) * 5]
        txt = f"🎫 *مدیریت تیکت‌ها* (صفحه {page + 1}/{pages})\n━━━━━━━━━━━━━━━━\n"
        kb = []
        for t in page_tickets:
            player = game_state["players"].get(t["user_id"], {}).get("kingdom_name", "?")
            priority = t.get("priority", {})
            status_emoji = "🟡" if t["status"] == "open" else "🟢" if t["status"] == "answered" else "⭐"
            prio_emoji = priority.get("emoji", "🟡")
            cat_name = {"bug": "🐛", "financial": "💰", "user": "👥", "guide": "📝", "suggestion": "📢"}.get(t.get("category", ""), "📌")
            rating_star = f" ({'⭐' * t['rating']})" if t.get("rating") else ""
            txt += f"{prio_emoji} {status_emoji} {cat_name} *{t['title'][:25]}*{rating_star}\n"
            txt += f"   👤 {player} | {datetime.fromtimestamp(t['time']).strftime('%Y/%m/%d')}\n\n"
            kb.append([{"text": f"📋 مشاهده {t['title'][:20]}", "callback_data": f"admin_view_ticket_{t['id']}"}])
        nav = []
        if page > 0:
            nav.append({"text": "⬅️ قبلی", "callback_data": f"admin_tickets_page_{page - 1}"})
        if page < pages - 1:
            nav.append({"text": "بعدی ➡️", "callback_data": f"admin_tickets_page_{page + 1}"})
        if nav:
            kb.append(nav)
        kb.append([{"text": "🔙 بازگشت", "callback_data": "menu_admin"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_ticket_detail(self, user_id, ticket_id):
        if user_id != ADMIN_ID:
            return
        ticket = None
        for t in game_state.get("tickets", []):
            if t["id"] == ticket_id:
                ticket = t
                break
        if not ticket:
            self.send_message(user_id, "❌ تیکت یافت نشد.")
            return
        player = game_state["players"].get(ticket["user_id"], {}).get("kingdom_name", "نامشخص")
        priority = ticket.get("priority", {})
        cat_name = {"bug": "🐛 گزارش باگ", "financial": "💰 مشکل مالی", "user": "👥 مشکل کاربری", "guide": "📝 سوال و راهنمایی", "suggestion": "📢 پیشنهاد و ایده"}.get(ticket.get("category", ""), "نامشخص")
        status_text = "🟡 در انتظار" if ticket["status"] == "open" else "🟢 پاسخ داده شده" if ticket["status"] == "answered" else "⭐ امتیاز داده شده" if ticket["status"] == "rated" else "🔴 بسته شده"
        rating_text = f"\n⭐ امتیاز کاربر: {'⭐' * ticket['rating']}" if ticket.get("rating") else ""
        comment_text = f"\n💬 نظر کاربر: {ticket['rating_comment']}" if ticket.get("rating_comment") else ""
        txt = f"🎫 *تیکت #{ticket['id']}*\n━━━━━━━━━━━━━━━━\n"
        txt += f"👤 بازیکن: {player}\n"
        txt += f"📂 دسته: {cat_name}\n"
        txt += f"⚡ اولویت: {priority.get('emoji', '🟡')} {priority.get('name', 'معمولی')} (پاسخ در {priority.get('hours', 12)} ساعت)\n"
        txt += f"📅 تاریخ: {datetime.fromtimestamp(ticket['time']).strftime('%Y/%m/%d %H:%M')}\n"
        txt += f"📊 وضعیت: {status_text}{rating_text}{comment_text}\n"
        txt += f"📝 *عنوان:* {ticket['title']}\n"
        txt += f"💬 *متن:*\n{ticket['message']}\n"
        if ticket.get("answer"):
            txt += f"\n💬 *پاسخ شما:*\n{ticket['answer']}\n"
            txt += f"📅 پاسخ در: {datetime.fromtimestamp(ticket.get('answer_time', ticket['time'])).strftime('%Y/%m/%d %H:%M')}"
        kb = []
        if ticket["status"] == "open":
            kb.append([{"text": "✏️ پاسخ به تیکت", "callback_data": f"admin_answer_ticket_{ticket_id}"}])
        elif ticket["status"] == "answered":
            kb.append([{"text": "✅ بستن تیکت", "callback_data": f"admin_close_ticket_{ticket_id}"}])
        kb.append([{"text": "🔙 بازگشت", "callback_data": "admin_tickets_panel"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_polls_panel(self, user_id):
        if user_id != ADMIN_ID:
            return
        active_polls = [p for p in game_state.get("polls", []) if p.get("active", True) and p.get("end_time", 0) > time.time()]
        txt = "📊 *مدیریت نظرسنجی‌ها*\n\n"
        if active_polls:
            txt += "*نظرسنجی‌های فعال:*\n"
            for poll in active_polls:
                txt += f"📌 {poll['question']}\n   پایان: {datetime.fromtimestamp(poll['end_time']).strftime('%Y/%m/%d %H:%M')}\n"
        else:
            txt += "❌ هیچ نظرسنجی فعالی وجود ندارد.\n"
        txt += "\nبرای ایجاد نظرسنجی جدید، روی دکمه زیر کلیک کنید."
        kb = [
            [{"text": "➕ ایجاد نظرسنجی جدید", "callback_data": "admin_create_poll"}],
            [{"text": "🔙 بازگشت", "callback_data": "menu_admin"}]
        ]
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_sale_panel(self, user_id):
        if user_id != ADMIN_ID:
            return
        sale_items = game_state.get("daily_sale", {})
        txt = "🏪 *تنظیم حراجی روزانه*\n\n"
        for i in range(1, 4):
            item = sale_items.get(str(i))
            if item:
                txt += f"{i}. {ITEM_NAMES_FA.get(item['item'], item['item'])} | 💰 {item['price']} طلا | 📊 {item['max_per_user']} عدد\n"
            else:
                txt += f"{i}. ❌ تنظیم نشده\n"
        kb = [
            [{"text": "✏️ تنظیم آیتم ۱", "callback_data": "admin_sale_set_1"}],
            [{"text": "✏️ تنظیم آیتم ۲", "callback_data": "admin_sale_set_2"}],
            [{"text": "✏️ تنظیم آیتم ۳", "callback_data": "admin_sale_set_3"}],
            [{"text": "🔄 ریست حراجی", "callback_data": "admin_sale_reset"}],
            [{"text": "🔙 بازگشت", "callback_data": "menu_admin"}]
        ]
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_sale_set_item(self, user_id, item_num, item_name, price, max_per_user):
        if user_id != ADMIN_ID:
            return
        game_state.setdefault("daily_sale", {})[str(item_num)] = {
            "item": item_name,
            "price": price,
            "max_per_user": max_per_user
        }
        save_data()
        for pid in game_state["players"]:
            self.send_notification(pid, "🏪 حراجی جدید", f"آیتم {ITEM_NAMES_FA.get(item_name, item_name)} با تخفیف ویژه در حراجی قرار گرفت!", "sale")

    def admin_players_panel(self, user_id):
        if user_id != ADMIN_ID:
            return
        kb = [
            [{"text": "✏️ ویرایش منابع", "callback_data": "admin_modify_player"}, {"text": "📝 تغییر نام", "callback_data": "admin_rename_player"}],
            [{"text": "🚫 بن کردن", "callback_data": "admin_ban"}, {"text": "🔓 رفع بن", "callback_data": "admin_unban"}],
            [{"text": "💀 حذف بازیکن", "callback_data": "admin_delete_player"}, {"text": "🕵️ افزودن جاسوسی", "callback_data": "admin_add_spy"}],
            [{"text": "💰 کمک به همه", "callback_data": "admin_give_gold"}, {"text": "🎁 پاداش ویژه", "callback_data": "admin_give_all"}],
            [{"text": "🔙 بازگشت", "callback_data": "menu_admin"}]
        ]
        self.send_message(user_id, "👥 *مدیریت بازیکنان*", {"inline_keyboard": kb})

    def admin_alliances_panel(self, user_id):
        if user_id != ADMIN_ID:
            return
        kb = [
            [{"text": "📋 لیست اتحادها", "callback_data": "admin_manage_alliances"}],
            [{"text": "🔙 بازگشت", "callback_data": "menu_admin"}]
        ]
        self.send_message(user_id, "🏰 *مدیریت اتحادها*", {"inline_keyboard": kb})

    def admin_news_panel(self, user_id):
        if user_id != ADMIN_ID:
            return
        kb = [
            [{"text": "📝 ارسال خبر", "callback_data": "admin_news"}, {"text": "🗑️ حذف اخبار", "callback_data": "admin_delete_news"}],
            [{"text": "🔙 بازگشت", "callback_data": "menu_admin"}]
        ]
        self.send_message(user_id, "📰 *مدیریت اخبار*", {"inline_keyboard": kb})

    def admin_manage_alliances_menu(self, user_id, page=0):
        if user_id != ADMIN_ID:
            return
        alliances = list(game_state.get("alliances", {}).items())
        total = len(alliances)
        pages = max(1, math.ceil(total / ALLIANCES_PER_PAGE))
        page = max(0, min(page, pages - 1))
        page_alliances = alliances[page * ALLIANCES_PER_PAGE:(page + 1) * ALLIANCES_PER_PAGE]
        if not alliances:
            self.send_message(user_id, "🏰 هیچ اتحادی نیست.")
            return
        txt = f"🏰 *مدیریت اتحادها* (صفحه {page + 1}/{pages})"
        kb = [[{"text": f"{ally.get('emblem', '🏰')} {ally['name']} ({len(ally['members'])} عضو)", "callback_data": f"admin_ally_manage_{aid}_{page}"}] for aid, ally in page_alliances]
        nav = []
        if page > 0:
            nav.append({"text": "⬅️ قبلی", "callback_data": f"admin_ally_page_{page - 1}"})
        if page < pages - 1:
            nav.append({"text": "بعدی ➡️", "callback_data": f"admin_ally_page_{page + 1}"})
        if nav:
            kb.append(nav)
        kb.append([{"text": "🔙 بازگشت", "callback_data": "admin_alliances_panel"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_alliance_detail_menu(self, user_id, aid):
        if user_id != ADMIN_ID or aid not in game_state["alliances"]:
            return
        ally = game_state["alliances"][aid]
        txt = f"🏰 *{ally.get('emblem', '🏰')} {ally['name']}*\n👥 اعضا: {len(ally['members'])}\n👑 رهبر: {game_state['players'].get(ally['leader_id'], {}).get('kingdom_name', '?')}\n📝 شرح: {ally.get('description', 'ندارد')}\n💰 خزانه طلا: {ally.get('treasury_gold', 0):,}\n🌾 خزانه غذا: {ally.get('treasury_food', 0):,}"
        kb = [
            [{"text": "✏️ تغییر نام", "callback_data": f"admin_ally_rename_{aid}"}],
            [{"text": "👑 تغییر رهبر", "callback_data": f"admin_ally_chleader_{aid}"}],
            [{"text": "👥 مدیریت اعضا", "callback_data": f"admin_ally_members_{aid}"}],
            [{"text": "🗑️ حذف اتحاد", "callback_data": f"admin_ally_delete_{aid}"}],
            [{"text": "🔙 بازگشت", "callback_data": "admin_manage_alliances"}]
        ]
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_alliance_members_menu(self, user_id, aid):
        if user_id != ADMIN_ID or aid not in game_state["alliances"]:
            return
        ally = game_state["alliances"][aid]
        txt = f"👥 *اعضای {ally['name']}*"
        kb = [[{"text": f"🚫 {game_state['players'][m]['kingdom_name']}", "callback_data": f"admin_ally_kick_{aid}_{m}"}] for m in ally["members"] if m in game_state["players"]]
        kb.append([{"text": "🔙 بازگشت", "callback_data": f"admin_ally_manage_{aid}_0"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_delete_news_menu(self, user_id, page=0):
        if user_id != ADMIN_ID:
            return
        news = game_state.get("news", [])
        if not news:
            self.send_message(user_id, "🗑️ هیچ خبری نیست.")
            return
        total = len(news)
        pages = max(1, math.ceil(total / NEWS_PER_PAGE))
        page = max(0, min(page, pages - 1))
        page_news = news[page * NEWS_PER_PAGE:(page + 1) * NEWS_PER_PAGE]
        txt = f"🗑️ *حذف اخبار* (صفحه {page + 1}/{pages})\n"
        kb = [[{"text": f"❌ {n['title'][:30]}", "callback_data": f"admin_delnews_{n['id']}_{page}"}] for n in page_news]
        nav = []
        if page > 0:
            nav.append({"text": "⬅️ قبلی", "callback_data": f"admin_delnews_page_{page - 1}"})
        if page < pages - 1:
            nav.append({"text": "بعدی ➡️", "callback_data": f"admin_delnews_page_{page + 1}"})
        if nav:
            kb.append(nav)
        kb.append([{"text": "🔙 بازگشت", "callback_data": "admin_news_panel"}])
        self.send_message(user_id, txt, {"inline_keyboard": kb})

    def admin_give_gold(self, user_id):
        if user_id != ADMIN_ID:
            return
        for p in game_state["players"].values():
            p["gold"] += 500
        save_data()
        self.send_message(user_id, "✅ ۵۰۰ طلا به همه داده شد")

    def admin_give_all(self, user_id):
        if user_id != ADMIN_ID:
            return
        for p in game_state["players"].values():
            p["gold"] += 1000
            p["food"] += 2000
        save_data()
        self.send_message(user_id, "✅ پاداش همگانی داده شد")

    # ==================== handle_message اصلی ====================
    def handle_message(self, msg):
        if "text" not in msg:
            return
        text = msg["text"]
        user_id = msg["from"]["id"]
        user_name = msg["from"].get("first_name", "کاربر")

        if not check_rate(user_id):
            self.send_message(user_id, "⏳ محدود شد")
            return
        if not self.check_rate_limit(user_id):
            self.send_message(user_id, "⏳ زیاد درخواست دادی، کمی صبر کن!")
            return

        if not self.check_channel_membership(user_id):
            self.send_join_channel_message(user_id)
            return

        if text.startswith("/message "):
            aid, ally = get_player_alliance(user_id)
            if not ally:
                self.send_message(user_id, "❌ شما عضو هیچ اتحادی نیستید.")
                return
            message = text[9:].strip()
            if not message:
                self.send_message(user_id, "❌ متن پیام را وارد کنید.")
                return
            game_state.setdefault("alliance_chats", {}).setdefault(aid, []).append({
                "user_id": str(user_id),
                "message": message,
                "time": time.time()
            })
            if len(game_state["alliance_chats"][aid]) > 100:
                game_state["alliance_chats"][aid] = game_state["alliance_chats"][aid][-100:]
            save_data()
            self.send_message(user_id, "✅ پیام شما در چت اتحاد ارسال شد.")
            return

        if str(user_id) in promo_code_creation:
            pc = promo_code_creation[str(user_id)]
            if pc["type"] == "sale":
                if pc["step"] == "select_item":
                    return
                elif pc["step"] == "enter_price":
                    try:
                        price = int(text)
                        if price <= 0:
                            self.send_message(user_id, "❌ عدد مثبت")
                            return
                        pc["sale_price"] = price
                        pc["step"] = "enter_limit"
                        self.send_message(user_id, "📊 حداکثر خرید هر نفر:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_sale_panel"}]]})
                        return
                    except:
                        self.send_message(user_id, "❌ عدد وارد کنید")
                        return
                elif pc["step"] == "enter_limit":
                    try:
                        limit = int(text)
                        if limit <= 0:
                            self.send_message(user_id, "❌ عدد مثبت")
                            return
                        item_num = pc["item_num"]
                        self.admin_sale_set_item(user_id, item_num, pc["selected_item"], pc["sale_price"], limit)
                        del promo_code_creation[str(user_id)]
                        save_data()
                        self.send_message(user_id, f"✅ آیتم {item_num} حراجی تنظیم شد!")
                        self.admin_sale_panel(user_id)
                        return
                    except:
                        self.send_message(user_id, "❌ عدد وارد کنید")
                        return
            return

        if str(user_id) in game_state.get("waiting_for", {}):
            wait = game_state["waiting_for"][str(user_id)]
            wait_type = wait.get("type")

            if wait_type == self.WaitType.ADMIN_PASSWORD:
                if text == ADMIN_PASSWORD:
                    game_state.setdefault("admin_session", {})[str(user_id)] = True
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    menu = self.admin_panel(user_id)
                    self.send_message(user_id, menu["text"], menu["reply_markup"])
                else:
                    self.send_message(user_id, "❌ رمز اشتباه است")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                return

            elif wait_type == self.WaitType.KINGDOM_NAME:
                try:
                    name = sanitize_name(text, user_id)
                except ValueError as e:
                    self.send_message(user_id, f"❌ {e}")
                    return
                if any(p['kingdom_name'].lower() == name.lower() for p in game_state['players'].values()):
                    self.send_message(user_id, "❌ تکراری")
                    return
                uid = str(user_id)
                game_state["players"][uid] = {
                    "player_name": user_name, "kingdom_name": name, "gold": 2000, "food": 3000,
                    "vikings": 10, "knights": 2, "archers": 8, "catapult": 0, "war_elephant": 0,
                    "alchemist": 0, "sword": 0, "lance": 0, "longbow": 0, "siege_tower": 0,
                    "war_drum": 0, "shield": 0, "armor": 0, "wall": 0, "tower": 0, "moat": 0,
                    "gold_mine": 0, "oil_rig": 0, "trade_post": 0, "house": 3, "farm": 2,
                    "workshop": 0, "hospital": 0, "tavern": 0, "market": 0, "barracks": 0,
                    "population": 300, "happiness": 75, "spy_quota": 0, "reputation": 0,
                    "last_transfer_time": 0, "last_attack_time": 0, "last_harvest_time": 0,
                    "last_wheel_date": "", "registration_time": time.time(), "battles_won": 0,
                    "defenses_won": 0, "total_gold_earned": 0, "total_units_trained": 0,
                    "total_buildings_built": 0, "loan_defaults": 0, "promo_codes_used": [],
                    "daily_sale_purchases": {}, "battles_won_today": 0, "gold_earned_today": 0, "units_trained_today": 0,
                    "rank_score": 1000, "rebirth_count": 0, "rebirth_title": ""
                }
                game_state.setdefault("registration_history", {})[uid] = time.time()
                self.send_message(user_id, f"🎖️ *به پایگاه نظامی {name} خوش آمدید، فرمانده {user_name}!*\n\n🌟 پایگاه شما با ۲۰۰۰ طلا و ۳۰۰۰ غذا کار خود را آغاز می‌کند.\n🪖 ارتشی کوچک اما مصمم در اختیار دارید.\n🏗️ با ساختن بناها، اقتصاد خود را تقویت کنید.\n🔥 آماده نبرد با دشمنان شوید!\n\n📖 گروهبان Apex کنار شماست تا راهنماییتان کند.\n🏅 با نبردهایتان امتیاز رتبه کسب کنید.\n🏦 برای دریافت کد تخفیف به بانک مرکزی بروید.\n\nباشد که نام شما در تاریخ جاودانه بماند...")
                if wait.get("referrer"):
                    ref = wait["referrer"]
                    if ref in game_state["players"]:
                        game_state["players"][ref]["gold"] += 10000
                        game_state["players"][ref]["reputation"] = game_state["players"][ref].get("reputation", 0) + 50
                        game_state["players"][uid]["gold"] += 10000
                        game_state["players"][uid]["reputation"] = game_state["players"][uid].get("reputation", 0) + 50
                        refd = game_state["referrals"].setdefault(ref, {"count": 0, "bonus": 0})
                        refd["count"] += 1
                        refd["bonus"] += 10000
                        game_state["players"][ref]["referral_count"] = game_state["players"][ref].get("referral_count", 0) + 1
                        safe_send(int(ref), f"🎁 ۱۰,۰۰۰ طلا + ۵۰ اعتبار پاداش دعوت از {name}!")
                        check_achievements(int(ref))
                del game_state["waiting_for"][uid]
                save_data()
                check_daily_login(user_id)
                menu = self.main_menu(user_id)
                self.send_message(user_id, menu["text"], menu["reply_markup"])
                return

            elif wait_type == self.WaitType.ALLIANCE_NAME:
                p = game_state["players"][str(user_id)]
                price = wait.get("price", PRICES["create_alliance"])
                if p["gold"] < price:
                    self.send_message(user_id, "❌ طلا کافی نیست")
                    return
                try:
                    name = sanitize_name(text, user_id)
                except ValueError as e:
                    self.send_message(user_id, f"❌ {e}")
                    return
                aid = str(int(time.time()))
                game_state["alliances"][aid] = {
                    "id": aid, "name": name, "leader_id": str(user_id), "members": [str(user_id)],
                    "power": calculate_power(p), "created_at": time.time(), "pending_requests": [],
                    "treasury_gold": 0, "treasury_food": 0, "description": "", "emblem": "🏰",
                    "member_roles": {str(user_id): "leader"}
                }
                p["gold"] -= price
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, f"✅ اتحاد {name} ایجاد شد!")
                return

            elif wait_type == self.WaitType.ALLIANCE_DEPOSIT_GOLD:
                try:
                    amount = int(text)
                    if amount <= 0:
                        self.send_message(user_id, "❌ عدد مثبت")
                        return
                    self.alliance_deposit_gold_amount(user_id, wait["aid"], amount)
                    del game_state["waiting_for"][str(user_id)]
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                return

            elif wait_type == self.WaitType.ALLIANCE_DEPOSIT_FOOD:
                try:
                    amount = int(text)
                    if amount <= 0:
                        self.send_message(user_id, "❌ عدد مثبت")
                        return
                    self.alliance_deposit_food_amount(user_id, wait["aid"], amount)
                    del game_state["waiting_for"][str(user_id)]
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                return

            elif wait_type == self.WaitType.ALLIANCE_INVITE:
                self.alliance_invite_send(user_id, wait["aid"], text)
                del game_state["waiting_for"][str(user_id)]
                return

            elif wait_type == self.WaitType.ALLIANCE_WAR:
                self.alliance_war_declare(user_id, wait["aid"], text)
                del game_state["waiting_for"][str(user_id)]
                return

            elif wait_type == self.WaitType.ALLIANCE_ROLES:
                parts = text.split()
                if len(parts) != 2:
                    self.send_message(user_id, "❌ فرمت نامعتبر. مثال: فرمانده leader")
                    return
                target_name = parts[0]
                new_role = parts[1]
                self.alliance_roles_change(user_id, wait["aid"], target_name, new_role)
                del game_state["waiting_for"][str(user_id)]
                return

            elif wait_type == self.WaitType.ALLIANCE_DESCRIPTION:
                self.alliance_description_change(user_id, wait["aid"], text)
                del game_state["waiting_for"][str(user_id)]
                return

            elif wait_type == self.WaitType.ALLIANCE_EMBLEM:
                self.alliance_emblem_change(user_id, wait["aid"], text)
                del game_state["waiting_for"][str(user_id)]
                return

            elif wait_type == self.WaitType.TRANSFER_OUTSIDE_NAME:
                target_id, target = self.search_country_by_name(text)
                if not target_id or target_id == str(user_id):
                    self.send_message(user_id, "❌ نامعتبر")
                    return
                wait["type"] = self.WaitType.TRANSFER_OUTSIDE_AMOUNT
                wait["target_id"] = target_id
                save_data()
                self.send_message(user_id, f"💰 مقدار طلا (حداکثر {MAX_TRANSFER_AMOUNT}):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
                return

            elif wait_type == self.WaitType.TRANSFER_OUTSIDE_AMOUNT:
                try:
                    amount = int(text)
                    if amount <= 0 or amount > MAX_TRANSFER_AMOUNT:
                        self.send_message(user_id, f"❌ ۱ تا {MAX_TRANSFER_AMOUNT}")
                        return
                    p = game_state["players"][str(user_id)]
                    if p["gold"] < amount:
                        self.send_message(user_id, "❌ طلا کمه")
                        return
                    if time.time() - p.get("last_transfer_time", 0) < TRANSFER_COOLDOWN:
                        self.send_message(user_id, "⏳ صبر کن")
                        return
                    fee = int(amount * TRANSFER_FEE)
                    net = amount - fee
                    p["gold"] -= amount
                    p["last_transfer_time"] = time.time()
                    game_state["players"][wait["target_id"]]["gold"] += net
                    game_state.setdefault("daily_transfers", {})[str(user_id)] = game_state.get("daily_transfers", {}).get(str(user_id), 0) + 1
                    game_state.setdefault("transfers", []).append({"from": str(user_id), "to": wait["target_id"], "amount": amount, "net": net, "fee": fee, "time": time.time()})
                    p["reputation"] = p.get("reputation", 0) + 5
                    log_activity(f"TRANSFER: {user_id} -> {wait['target_id']} | {amount}")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    safe_send(int(wait["target_id"]), f"💰 {net} طلا از {p['kingdom_name']} دریافت کردی")
                    self.send_message(user_id, f"✅ {amount} طلا منتقل شد (کارمزد {fee})")
                    return
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                    return

            elif wait_type == self.WaitType.STATEMENT:
                if contains_url(text):
                    game_state["players"][str(user_id)]["reputation"] = game_state["players"][str(user_id)].get("reputation", 0) - 5
                    self.send_message(user_id, "❌ لینک مجاز نیست")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    return
                stmt = {"id": str(int(time.time())), "author": game_state["players"][str(user_id)]["kingdom_name"], "content": text, "time": time.time()}
                game_state.setdefault("statements", []).append(stmt)
                game_state["players"][str(user_id)]["reputation"] = game_state["players"][str(user_id)].get("reputation", 0) + 2
                del game_state["waiting_for"][str(user_id)]
                save_data()
                safe_send(STATEMENTS_CHANNEL, f"📢 *بیانیه از {stmt['author']}*\n\n{text}")
                self.send_message(user_id, "✅ بیانیه منتشر شد.")
                return

            elif wait_type == self.WaitType.BULK_TRAIN:
                try:
                    amount = int(text)
                    if amount <= 0:
                        self.send_message(user_id, "❌ عدد مثبت")
                        return
                    p = game_state["players"][str(user_id)]
                    unit = wait["unit"]
                    price = wait["price"]
                    food_cost = wait.get("food_cost", 0)
                    total_cost = price * amount
                    total_food = food_cost * amount
                    barracks_limit = p.get("barracks", 0) * 30
                    pop_limit = p["population"] // 100 * 5
                    force_limit = barracks_limit + pop_limit
                    current_force = sum(p.get(u, 0) for u in UNIT_POWER)
                    if force_limit > 0 and current_force + amount > force_limit:
                        self.send_message(user_id, f"❌ سقف نیرو پر شده! ({current_force}/{force_limit})\n🏛️ پادگان نظامی بساز یا جمعیت رو ببر بالا.")
                        return
                    if p["gold"] < total_cost:
                        self.send_message(user_id, f"❌ طلا کمه (نیاز: {total_cost})")
                        return
                    if p["food"] < total_food:
                        self.send_message(user_id, f"❌ غذا کمه (نیاز: {total_food})")
                        return
                    p["gold"] -= total_cost
                    p["food"] -= total_food
                    p[unit] = p.get(unit, 0) + amount
                    p["total_units_trained"] = p.get("total_units_trained", 0) + amount
                    self.update_mission_progress(user_id, "train", amount)
                    add_xp(user_id, amount * 2)
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    self.send_message(user_id, f"✅ {amount} {ITEM_NAMES_FA.get(unit, unit)} آموزش داده شد.\n💰 {total_cost} طلا | 🍞 {total_food} غذا")
                    return
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                    return

            elif wait_type == self.WaitType.BULK_BUY:
                try:
                    amount = int(text)
                    if amount <= 0:
                        self.send_message(user_id, "❌ عدد مثبت")
                        return
                    p = game_state["players"][str(user_id)]
                    equip = wait["equip"]
                    price = wait["price"]
                    total_cost = price * amount
                    if p["gold"] < total_cost:
                        self.send_message(user_id, f"❌ طلا کمه")
                        return
                    p["gold"] -= total_cost
                    p[equip] = p.get(equip, 0) + amount
                    add_xp(user_id, amount * 3)
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    self.send_message(user_id, f"✅ {amount} {ITEM_NAMES_FA.get(equip, equip)} خریداری شد.")
                    return
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                    return

            elif wait_type == self.WaitType.BULK_BUILD:
                try:
                    amount = int(text)
                    if amount <= 0:
                        self.send_message(user_id, "❌ عدد مثبت")
                        return
                    p = game_state["players"][str(user_id)]
                    bld = wait["bld"]
                    price = wait["price"]
                    total_cost = price * amount
                    if p["gold"] < total_cost:
                        self.send_message(user_id, f"❌ طلا کمه")
                        return
                    p["gold"] -= total_cost
                    p[bld] = p.get(bld, 0) + amount
                    p["total_buildings_built"] = p.get("total_buildings_built", 0) + amount
                    if bld == "house":
                        p["population"] += 50 * amount
                    add_xp(user_id, amount * 5)
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    self.send_message(user_id, f"✅ {amount} {ITEM_NAMES_FA.get(bld, bld)} ساخته شد.")
                    return
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                    return

            elif wait_type == self.WaitType.ADMIN_RENAME and wait.get("step") != "target":
                if wait.get("type") == self.WaitType.ADMIN_RENAME and wait.get("price"):
                    p = game_state["players"][str(user_id)]
                    price = wait.get("price", PRICES["change_name"])
                    if p["gold"] < price:
                        self.send_message(user_id, "❌ طلا کافی نیست")
                        return
                    try:
                        name = sanitize_name(text, user_id)
                    except ValueError as e:
                        self.send_message(user_id, f"❌ {e}")
                        return
                    if any(p2['kingdom_name'].lower() == name.lower() for p2 in game_state['players'].values()):
                        self.send_message(user_id, "❌ تکراری")
                        return
                    p["gold"] -= price
                    old = p["kingdom_name"]
                    p["kingdom_name"] = name
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    self.send_message(user_id, f"✅ نام پایگاه از {old} به {name} تغییر یافت.")
                return

            elif wait_type == self.WaitType.ADMIN_RENAME and wait.get("step") == "target":
                target_id, target = self.search_country_by_name(text)
                if not target_id:
                    self.send_message(user_id, "❌ پایگاه یافت نشد")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    return
                game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_RENAME, "step": "new_name", "target_id": target_id, "cancelable": True}
                save_data()
                self.send_message(user_id, f"📝 نام جدید برای {text}:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_players_panel"}]]})
                return

            elif wait_type == self.WaitType.ADMIN_RENAME and wait.get("step") == "new_name":
                target_id = wait["target_id"]
                new_name = text
                if any(p['kingdom_name'].lower() == new_name.lower() for pid, p in game_state['players'].items() if pid != target_id):
                    self.send_message(user_id, "❌ تکراری")
                    return
                old_name = game_state['players'][target_id]['kingdom_name']
                game_state['players'][target_id]['kingdom_name'] = new_name
                del game_state["waiting_for"][str(user_id)]
                save_data()
                safe_send(int(target_id), f"📝 ادمین نام پایگاه شما را به {new_name} تغییر داد.")
                self.send_message(user_id, f"✅ {old_name} به {new_name} تغییر یافت.")
                return

            elif wait_type == self.WaitType.ADMIN_BAN:
                target_id, target = self.search_country_by_name(text)
                if not target_id:
                    self.send_message(user_id, "❌ پایگاه یافت نشد")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    return
                game_state.setdefault("banned_kingdoms", []).append(target_id)
                save_data()
                safe_send(int(target_id), "🚫 شما بن شده‌اید.")
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, f"✅ {text} بن شد.")
                return

            elif wait_type == self.WaitType.ADMIN_UNBAN:
                target_id, target = self.search_country_by_name(text)
                if not target_id:
                    self.send_message(user_id, "❌ پایگاه یافت نشد")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    return
                if target_id in game_state.get("banned_kingdoms", []):
                    game_state["banned_kingdoms"].remove(target_id)
                    save_data()
                    self.send_message(user_id, f"✅ بن {text} رفع شد.")
                else:
                    self.send_message(user_id, "❌ این پایگاه بن نشده است.")
                del game_state["waiting_for"][str(user_id)]
                return

            elif wait_type == self.WaitType.ADMIN_DELETE:
                target_id, target = self.search_country_by_name(text)
                if not target_id:
                    self.send_message(user_id, "❌ پایگاه یافت نشد")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    return
                for aid, ally in list(game_state["alliances"].items()):
                    if target_id in ally["members"]:
                        ally["members"].remove(target_id)
                        if target_id in ally.get("member_roles", {}):
                            del ally["member_roles"][target_id]
                        if ally["leader_id"] == target_id:
                            if ally["members"]:
                                ally["leader_id"] = ally["members"][0]
                                ally["member_roles"][ally["leader_id"]] = "leader"
                            else:
                                del game_state["alliances"][aid]
                if target_id in game_state["players"]:
                    del game_state["players"][target_id]
                if target_id in game_state.get("banned_kingdoms", []):
                    game_state["banned_kingdoms"].remove(target_id)
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, f"✅ بازیکن {text} حذف شد.")
                return

            elif wait_type == self.WaitType.ADMIN_ADD_SPY:
                target_id, target = self.search_country_by_name(text)
                if not target_id:
                    self.send_message(user_id, "❌ پایگاه یافت نشد")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    return
                game_state["players"][target_id]["spy_quota"] = game_state["players"][target_id].get("spy_quota", 0) + 1
                save_data()
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, f"✅ سهمیه جاسوسی به {text} اضافه شد.")
                return

            elif wait_type == self.WaitType.ADMIN_MODIFY and "field" in wait and wait.get("step") == "value":
                try:
                    value = int(text)
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                    return
                target_id = wait["target_id"]
                field = wait.get("field", "gold")
                if field == "xp":
                    game_state.setdefault("player_rank_xp", {})[target_id] = value
                else:
                    game_state["players"][target_id][field] = value
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, f"✅ {field} به {value} تغییر یافت.")
                return

            elif wait_type == self.WaitType.ADMIN_MODIFY and wait.get("step") == "target":
                target_id, target = self.search_country_by_name(text)
                if not target_id:
                    self.send_message(user_id, "❌ پایگاه یافت نشد")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    return
                self.admin_players_panel_with_target(user_id, target_id)
                del game_state["waiting_for"][str(user_id)]
                return

            elif wait_type == self.WaitType.ALLIANCE_RENAME:
                aid = wait["aid"]
                game_state["alliances"][aid]["name"] = text
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, f"✅ نام اتحاد به {text} تغییر یافت.")
                return

            elif wait_type == self.WaitType.ALLIANCE_CHLEADER:
                aid = wait["aid"]
                target_id, target = self.search_country_by_name(text)
                if not target_id or target_id not in game_state["alliances"][aid]["members"]:
                    self.send_message(user_id, "❌ عضو یافت نشد")
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    return
                ally = game_state["alliances"][aid]
                ally["leader_id"] = target_id
                ally["member_roles"][target_id] = "leader"
                del game_state["waiting_for"][str(user_id)]
                save_data()
                safe_send(int(target_id), f"👑 شما رهبر جدید اتحاد {ally['name']} شدید.")
                self.send_message(user_id, f"✅ رهبر به {target['kingdom_name']} تغییر یافت.")
                return

            elif wait_type == self.WaitType.ADMIN_NEWS and wait.get("step") == "title":
                game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.ADMIN_NEWS, "step": "content", "title": text, "cancelable": True}
                save_data()
                self.send_message(user_id, "📝 متن خبر را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
                return

            elif wait_type == self.WaitType.ADMIN_NEWS and wait.get("step") == "content":
                title = wait["title"]
                news = {"id": str(int(time.time())), "title": title, "content": text, "author": "مدیریت", "time": time.time()}
                game_state.setdefault("news", []).append(news)
                for pid in game_state["players"]:
                    safe_send(int(pid), f"📰 *{title}*\n\n{text}\n- مدیریت")
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, "✅ خبر منتشر شد.")
                return

            elif wait_type == self.WaitType.ADMIN_BROADCAST:
                for pid in game_state["players"]:
                    safe_send(int(pid), f"📢 *پیام مدیریت*\n\n{text}")
                    self.send_notification(pid, "📢 پیام همگانی", text, "broadcast")
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, "✅ پیام همگانی ارسال شد.")
                return

            elif wait_type == self.WaitType.PHONEBOOK_SEARCH:
                menu = self.admin_phonebook_menu(user_id, 0, text)
                self.send_message(user_id, menu["text"], menu["reply_markup"])
                del game_state["waiting_for"][str(user_id)]
                save_data()
                return

            elif wait_type == self.WaitType.NEW_TICKET and wait.get("step") == "title":
                if len(text) > 50:
                    self.send_message(user_id, "❌ عنوان بیش از ۵۰ کاراکتر است.")
                    return
                wait["title"] = text
                wait["step"] = "message"
                save_data()
                self.send_message(user_id, "💬 متن تیکت را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
                return

            elif wait_type == self.WaitType.NEW_TICKET and wait.get("step") == "message":
                if len(text) < 5:
                    self.send_message(user_id, "❌ متن تیکت حداقل ۵ کاراکتر باشد.")
                    return
                ticket_id = str(int(time.time()))
                priority = wait.get("priority", {"name": "معمولی", "emoji": "🟡", "hours": 12})
                ticket = {
                    "id": ticket_id,
                    "user_id": str(user_id),
                    "title": wait["title"],
                    "message": text,
                    "time": time.time(),
                    "status": "open",
                    "category": wait.get("category", "user"),
                    "category_name": wait.get("category_name", "نامشخص"),
                    "priority": priority,
                    "answer": None,
                    "answer_time": None,
                    "viewed": False,
                    "rating": None,
                    "rating_comment": None
                }
                game_state.setdefault("tickets", []).append(ticket)
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, f"✅ تیکت شما با شماره {ticket_id} ثبت شد.\n⚡ اولویت: {priority['emoji']} {priority['name']}\n⏳ زمان پاسخ: حداکثر {priority['hours']} ساعت")
                safe_send(ADMIN_ID, f"🎫 تیکت جدید:\n👤 {game_state['players'][str(user_id)]['kingdom_name']}\n📂 {wait.get('category_name', 'نامشخص')}\n⚡ {priority['emoji']} {priority['name']}\n📝 {wait['title']}")
                return

            elif wait_type == self.WaitType.ADMIN_ANSWER_TICKET:
                answer = text
                ticket_id = wait["ticket_id"]
                for t in game_state.get("tickets", []):
                    if t["id"] == ticket_id:
                        t["answer"] = answer
                        t["answer_time"] = time.time()
                        t["status"] = "answered"
                        t["viewed"] = False
                        save_data()
                        safe_send(int(t["user_id"]), f"🎫 *پاسخ به تیکت شما*\n━━━━━━━━━━━━━━━━\n📝 عنوان: {t['title']}\n💬 پاسخ مدیریت:\n{answer}\n\n⭐ لطفاً پس از مشاهده پاسخ، به تیکت امتیاز دهید.")
                        self.send_notification(t["user_id"], "🎫 پاسخ تیکت", f"تیکت شما با عنوان '{t['title']}' پاسخ داده شد. لطفاً امتیاز دهید.", "ticket")
                        self.send_message(user_id, "✅ پاسخ تیکت ارسال شد.")
                        del game_state["waiting_for"][str(user_id)]
                        return
                self.send_message(user_id, "❌ تیکت یافت نشد.")
                del game_state["waiting_for"][str(user_id)]
                return

            elif wait_type == self.WaitType.ADMIN_CREATE_POLL:
                if wait.get("step") == "question":
                    wait["question"] = text
                    wait["step"] = "options"
                    save_data()
                    self.send_message(user_id, "📊 گزینه‌های نظرسنجی را وارد کنید (حداکثر ۵ گزینه، با کاما جدا کنید):\nمثال: گزینه ۱, گزینه ۲, گزینه ۳", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_polls_panel"}]]})
                    return
                elif wait.get("step") == "options":
                    options = [opt.strip() for opt in text.split(",")]
                    if len(options) < 2 or len(options) > 5:
                        self.send_message(user_id, "❌ تعداد گزینه‌ها باید بین ۲ تا ۵ باشد.")
                        return
                    wait["options"] = options
                    wait["step"] = "duration"
                    save_data()
                    self.send_message(user_id, "⏳ مدت زمان نظرسنجی را به ساعت وارد کنید (مثال: 24 برای ۲۴ ساعت):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_polls_panel"}]]})
                    return
                elif wait.get("step") == "duration":
                    try:
                        hours = int(text)
                        if hours < 1 or hours > 168:
                            self.send_message(user_id, "❌ مدت زمان باید بین ۱ تا ۱۶۸ ساعت باشد.")
                            return
                        poll_id = str(int(time.time()))
                        poll = {
                            "id": poll_id,
                            "question": wait["question"],
                            "options": wait["options"],
                            "end_time": time.time() + hours * 3600,
                            "active": True,
                            "voters": [],
                            "votes": {},
                            "created_by": user_id,
                            "created_at": time.time()
                        }
                        game_state.setdefault("polls", []).append(poll)
                        del game_state["waiting_for"][str(user_id)]
                        save_data()
                        for pid in game_state["players"]:
                            self.send_notification(pid, "📊 نظرسنجی جدید", f"نظرسنجی '{wait['question']}' شروع شد. از منوی نظرسنجی‌ها رای دهید!", "broadcast")
                        self.send_message(user_id, f"✅ نظرسنجی با موفقیت ایجاد شد! {len(wait['options'])} گزینه، {hours} ساعت مهلت.")
                        self.admin_polls_panel(user_id)
                        return
                    except:
                        self.send_message(user_id, "❌ عدد وارد کنید")
                        return

            elif wait_type == self.WaitType.REPORT_VIOLATION and wait.get("step") == "target":
                target_id, target = self.search_country_by_name(text)
                if not target_id:
                    self.send_message(user_id, "❌ پایگاه یافت نشد.")
                    return
                wait["target_id"] = target_id
                wait["target_name"] = target["kingdom_name"]
                wait["step"] = "reason"
                save_data()
                self.send_message(user_id, f"🚨 دلیل تخلف بازیکن {target['kingdom_name']} را وارد کنید:", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "back_main"}]]})
                return

            elif wait_type == self.WaitType.REPORT_VIOLATION and wait.get("step") == "reason":
                target_name = wait["target_name"]
                reporter = game_state["players"][str(user_id)]["kingdom_name"]
                report = f"🚨 گزارش تخلف جدید\n━━━━━━━━━━━━━━━━\n👤 گزارش‌دهنده: {reporter}\n🎯 متخلف: {target_name}\n📝 شرح:\n{text}"
                game_state.setdefault("reports", []).append({
                    "id": str(int(time.time())),
                    "reporter": reporter,
                    "target": target_name,
                    "reason": text,
                    "time": time.time(),
                    "viewed": False
                })
                safe_send(ADMIN_ID, report)
                del game_state["waiting_for"][str(user_id)]
                save_data()
                self.send_message(user_id, "✅ گزارش تخلف شما به مدیریت ارسال شد.")
                return

            elif wait_type == self.WaitType.REQUEST_LOAN:
                try:
                    amount = int(text)
                    if amount < 1000 or amount > 500000:
                        self.send_message(user_id, "❌ بین ۱,۰۰۰ تا ۵۰۰,۰۰۰")
                        return
                    p = game_state["players"][str(user_id)]
                    if p.get("loan_defaults", 0) >= 3:
                        self.send_message(user_id, "❌ شما ۳ بار وام رو پس ندادین. ممنوع‌الوام هستید.")
                        del game_state["waiting_for"][str(user_id)]
                        save_data()
                        return
                    if any(not l.get("paid", False) for l in game_state.get("active_loans", {}).values() if l["player_id"] == str(user_id)):
                        self.send_message(user_id, "❌ یه وام فعال داری. اول اونو تسویه کن.")
                        del game_state["waiting_for"][str(user_id)]
                        save_data()
                        return
                    loan_id = str(int(time.time()))
                    loan = {
                        "id": loan_id, "player_id": str(user_id), "amount": amount,
                        "amount_due": int(amount * (1 + LOAN_INTEREST_RATE)),
                        "request_time": time.time(), "due_date": time.time() + LOAN_DURATION_DAYS * 24 * 3600,
                        "processed": False, "paid": False
                    }
                    game_state.setdefault("loan_requests", []).append(loan)
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    safe_send(ADMIN_ID, f"🏦 درخواست وام جدید:\n👤 {p['kingdom_name']}\n💰 {amount:,} طلا")
                    self.send_message(user_id, f"🏦 *درخواست وام ثبت شد!*\n💰 مبلغ: {amount:,} طلا\n💸 بازپرداخت: {loan['amount_due']:,} طلا\n📅 مهلت: {LOAN_DURATION_DAYS} روز\n⏳ منتظر تأیید مدیریت...")
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                return

            elif wait_type == self.WaitType.DAILY_SALE:
                try:
                    amount = int(text)
                    if amount <= 0:
                        self.send_message(user_id, "❌ عدد مثبت")
                        return
                    item_id = wait["item_id"]
                    sale_items = game_state.get("daily_sale", {})
                    item = sale_items.get(item_id)
                    if not item:
                        self.send_message(user_id, "❌ آیتم یافت نشد")
                        return
                    user_purchases = game_state.get("daily_sale_used", {}).get(str(user_id), {}).get(item_id, 0)
                    remaining = item["max_per_user"] - user_purchases
                    if amount > remaining:
                        self.send_message(user_id, f"❌ حداکثر {remaining}")
                        return
                    p = game_state["players"][str(user_id)]
                    total_cost = item["price"] * amount
                    if p["gold"] < total_cost:
                        self.send_message(user_id, "❌ طلا کافی نیست")
                        return
                    p["gold"] -= total_cost
                    if item["item"] == "gold":
                        p["gold"] += amount
                    elif item["item"] == "food":
                        p["food"] += amount
                    else:
                        p[item["item"]] = p.get(item["item"], 0) + amount
                    game_state.setdefault("daily_sale_used", {}).setdefault(str(user_id), {})[item_id] = user_purchases + amount
                    del game_state["waiting_for"][str(user_id)]
                    save_data()
                    self.send_message(user_id, f"✅ {amount} {ITEM_NAMES_FA.get(item['item'], item['item'])} خریدی! ({total_cost} طلا)")
                    return
                except:
                    self.send_message(user_id, "❌ عدد وارد کنید")
                    return

            elif wait_type == self.WaitType.PROMO_CODE_CREATE:
                if wait.get("step") == "discount":
                    try:
                        discount = int(text)
                        if discount < 5 or discount > 75:
                            self.send_message(user_id, "❌ تخفیف باید بین ۵ تا ۷۵ درصد باشد.")
                            return
                        wait["discount"] = discount
                        wait["step"] = "max_uses"
                        save_data()
                        self.send_message(user_id, "👥 حداکثر چند نفر می‌توانند استفاده کنند؟ (عدد وارد کنید):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_promo_panel"}]]})
                        return
                    except:
                        self.send_message(user_id, "❌ عدد وارد کنید")
                        return
                elif wait.get("step") == "max_uses":
                    try:
                        max_uses = int(text)
                        if max_uses < 1 or max_uses > 100:
                            self.send_message(user_id, "❌ تعداد باید بین ۱ تا ۱۰۰ باشد.")
                            return
                        wait["max_uses"] = max_uses
                        wait["step"] = "expire_days"
                        save_data()
                        self.send_message(user_id, "⏳ چند روز معتبر باشد؟ (عدد وارد کنید):", {"inline_keyboard": [[{"text": "❌ لغو", "callback_data": "admin_promo_panel"}]]})
                        return
                    except:
                        self.send_message(user_id, "❌ عدد وارد کنید")
                        return
                elif wait.get("step") == "expire_days":
                    try:
                        expire_days = int(text)
                        if expire_days < 1 or expire_days > 30:
                            self.send_message(user_id, "❌ مدت باید بین ۱ تا ۳۰ روز باشد.")
                            return
                        self.create_promo_code(user_id, wait["discount"], wait["max_uses"], expire_days)
                        del game_state["waiting_for"][str(user_id)]
                        save_data()
                        self.admin_promo_panel(user_id)
                        return
                    except:
                        self.send_message(user_id, "❌ عدد وارد کنید")
                        return

        if text.startswith("/start"):
            if str(user_id) in game_state["players"]:
                if str(user_id) in game_state.get("banned_kingdoms", []):
                    self.send_message(user_id, "🚫 بن شده‌اید")
                    return
                if not self.check_channel_membership(user_id):
                    self.send_join_channel_message(user_id)
                    return
                check_daily_login(user_id)
                menu = self.main_menu(user_id)
                self.send_message(user_id, menu["text"], menu["reply_markup"])
                return
            if not self.check_channel_membership(user_id):
                self.send_join_channel_message(user_id)
                return
            parts = text.split()
            referrer = parts[1] if len(parts) > 1 and parts[1].isdigit() else None
            game_state["waiting_for"][str(user_id)] = {"type": self.WaitType.KINGDOM_NAME, "referrer": referrer, "cancelable": False}
            save_data()
            self.send_message(user_id, "⚔️ به Apex Matrix خوش آمدید!\n📝 نام پایگاه خود را وارد کنید:\n\n🏅 با پیروزی در نبردها، امتیاز رتبه کسب کنید.\n🏦 برای دریافت کد تخفیف به بانک مرکزی بروید.")
            return

    def admin_players_panel_with_target(self, user_id, target_id):
        if user_id != ADMIN_ID:
            return
        p = game_state["players"].get(target_id)
        if not p:
            self.send_message(user_id, "❌ بازیکن یافت نشد.")
            return
        txt = f"✏️ *ویرایش {p['kingdom_name']}*\n\nلطفاً گزینه مورد نظر را انتخاب کنید:"
        kb = [
            [{"text": "💰 طلا", "callback_data": f"admin_set_gold_{target_id}"}, {"text": "🌾 غذا", "callback_data": f"admin_set_food_{target_id}"}],
            [{"text": "⭐ اعتبار", "callback_data": f"admin_set_rep_{target_id}"}, {"text": "📊 XP", "callback_data": f"admin_set_xp_{target_id}"}],
            [{"text": "⚔️ نیروها", "callback_data": f"admin_set_units_{target_id}"}, {"text": "🏗️ ساختمان‌ها", "callback_data": f"admin_set_buildings_{target_id}"}],
            [{"text": "🛡️ تجهیزات", "callback_data": f"admin_set_equipment_{target_id}"}],
            [{"text": "🔙 بازگشت", "callback_data": "admin_players_panel"}]
        ]
        self.send_message(user_id, txt, {"inline_keyboard": kb})

if __name__ == "__main__":
    bot = CrownCrossBot()
    bot.run_bot_safely()
