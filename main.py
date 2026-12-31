import os
import telebot
from telebot import types

TOKEN = os.environ.get('TELEBOT_TOKEN')
if not TOKEN:
    raise ValueError("TELEBOT_TOKEN is not set in environment variables!")

bot = telebot.TeleBot(TOKEN)

# ۱. منوی اصلی
def main_menu_keyboard():
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton("🎁 انتخاب هوشمند کادو (شروع)", callback_data="flow_start")
    b2 = types.InlineKeyboardButton("👶 راهنمای سنین", callback_data="guide_age")
    b3 = types.InlineKeyboardButton("📞 تماس و سفارش", callback_data="support")
    b4 = types.InlineKeyboardButton("ℹ️ درباره کادوچی", callback_data="about")
    keyboard.add(b1)
    keyboard.add(b2, b4)
    keyboard.add(b3)
    return keyboard

# ۲. انتخاب مناسبت
def occ_keyboard():
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    o1 = types.InlineKeyboardButton("🎂 جشن تولد", callback_data="occ:birthday")
    o2 = types.InlineKeyboardButton("🎒 هدیه مدرسه و تشویقی", callback_data="occ:school")
    o3 = types.InlineKeyboardButton("🍼 سیسمونی و نوزادی", callback_data="occ:baby")
    o4 = types.InlineKeyboardButton("✨ مناسبت‌های دیگر", callback_data="occ:general")
    back = types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main")
    keyboard.add(o1, o2)
    keyboard.add(o3, o4)
    keyboard.add(back)
    return keyboard

# ۳. انتخاب نسبت و جنسیت
def rel_keyboard(occ_code):
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    r1 = types.InlineKeyboardButton("👦 آقا پسرم", callback_data=f"rel:boy:{occ_code}")
    r2 = types.InlineKeyboardButton("👧 دختر خانم گلم", callback_data=f"rel:girl:{occ_code}")
    r3 = types.InlineKeyboardButton("👶 نوزاد گل (پسر/دختر)", callback_data=f"rel:baby_gen:{occ_code}")
    r4 = types.InlineKeyboardButton("👵 نوه عزیزم", callback_data=f"rel:grandchild:{occ_code}")
    r5 = types.InlineKeyboardButton("🌸 خواهرزاده / برادرزاده", callback_data=f"rel:niece_nephew:{occ_code}")
    r6 = types.InlineKeyboardButton("💖 فرزند دوست / همسایه", callback_data=f"rel:friend:{occ_code}")
    back = types.InlineKeyboardButton("🔙 مرحله قبل (مناسبت)", callback_data="flow_start")
    keyboard.add(r1, r2)
    keyboard.add(r3, r4)
    keyboard.add(r5, r6)
    keyboard.add(back)
    return keyboard

# ۴. انتخاب رده سنی
def age_keyboard(occ_code, rel_code):
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    a1 = types.InlineKeyboardButton("🍼 ۰ تا ۱ سال", callback_data=f"age:0_1:{occ_code}:{rel_code}")
    a2 = types.InlineKeyboardButton("🧸 ۱ تا ۳ سال", callback_data=f"age:1_3:{occ_code}:{rel_code}")
    a3 = types.InlineKeyboardButton("🎨 ۳ تا ۶ سال", callback_data=f"age:3_6:{occ_code}:{rel_code}")
    a4 = types.InlineKeyboardButton("🧩 ۶ تا ۱۰ سال", callback_data=f"age:6_10:{occ_code}:{rel_code}")
    a5 = types.InlineKeyboardButton("🚀 بالای ۱۰ سال", callback_data=f"age:10_plus:{occ_code}:{rel_code}")
    back = types.InlineKeyboardButton("🔙 مرحله قبل (نسبت)", callback_data=f"occ:{occ_code}")
    keyboard.add(a1, a2)
    keyboard.add(a3, a4)
    keyboard.add(a5)
    keyboard.add(back)
    return keyboard

# ۵. انتخاب سبک هدیه
def style_keyboard(occ_code, rel_code, age_code):
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    s1 = types.InlineKeyboardButton("🎓 آموزشی و فکری", callback_data=f"sty:edu:{occ_code}:{rel_code}:{age_code}")
    s2 = types.InlineKeyboardButton("🎪 اسباب‌بازی و سرگرمی", callback_data=f"sty:fun:{occ_code}:{rel_code}:{age_code}")
    s3 = types.InlineKeyboardButton("🦄 فانتزی و کیوت", callback_data=f"sty:fantasy:{occ_code}:{rel_code}:{age_code}")
    s4 = types.InlineKeyboardButton("⚽️ ورزشی و پرتحرک", callback_data=f"sty:sport:{occ_code}:{rel_code}:{age_code}")
    s5 = types.InlineKeyboardButton("👕 لباس و پوشاک", callback_data=f"sty:clothes:{occ_code}:{rel_code}:{age_code}")
    s6 = types.InlineKeyboardButton("💳 کارت هدیه کادوچی", callback_data=f"sty:giftcard:{occ_code}:{rel_code}:{age_code}")
    back = types.InlineKeyboardButton("🔙 مرحله قبل (سن)", callback_data=f"rel:{rel_code}:{occ_code}")
    keyboard.add(s1, s2)
    keyboard.add(s3, s4)
    keyboard.add(s5, s6)
    keyboard.add(back)
    return keyboard

# ۶. انتخاب بودجه
def budget_keyboard(occ_code, rel_code, age_code, style_code):
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton("💰 زیر ۳۰۰ هزار تومان", callback_data=f"bud:u300:{occ_code}:{rel_code}:{age_code}:{style_code}")
    b2 = types.InlineKeyboardButton("💰 ۳۰۰ تا ۷۰۰ هزار تومان", callback_data=f"bud:300_700:{occ_code}:{rel_code}:{age_code}:{style_code}")
    b3 = types.InlineKeyboardButton("💰 ۷۰۰ تا ۱ میلیون", callback_data=f"bud:700_1m:{occ_code}:{rel_code}:{age_code}:{style_code}")
    b4 = types.InlineKeyboardButton("💰 ۱ تا ۲ میلیون", callback_data=f"bud:1m_2m:{occ_code}:{rel_code}:{age_code}:{style_code}")
    b5 = types.InlineKeyboardButton("💎 بالای ۲ میلیون تومان", callback_data=f"bud:a2m:{occ_code}:{rel_code}:{age_code}:{style_code}")
    back = types.InlineKeyboardButton("🔙 مرحله قبل (سبک)", callback_data=f"age:{age_code}:{occ_code}:{rel_code}")
    keyboard.add(b1)
    keyboard.add(b2, b3)
    keyboard.add(b4, b5)
    keyboard.add(back)
    return keyboard

# دستور استارت
@bot.message_handler(commands=['start'])
def handle_start(message):
    text = (
        "سلام دوست مهربونم! به **کادوچی** خوش اومدی 🎁✨\n\n"
        "من اینجام تا با چند تا سوال ساده و متناسب با بودجه‌ت، بهترین کادو رو بهت معرفی کنم.\n\n"
        "بریم شروع کنیم؟ 👇"
    )
    bot.send_message(message.chat.id, text, reply_markup=main_menu_keyboard(), parse_mode="Markdown")

# احوال‌پرسی و پیام‌های متنی
@bot.message_handler(func=lambda msg: True)
def handle_text(message):
    text = message.text.strip().lower()
    if any(w in text for w in ['سلام', 'درود', 'صبح بخیر', 'عصر بخیر']):
        bot.send_message(message.chat.id, "سلام و درود به روی ماهت! روزت سرشار از شادی و برکت باشه ❤️\nبرای انتخاب کادو روی دکمه زیر بزن:", reply_markup=main_menu_keyboard())
    elif any(w in text for w in ['خوبی', 'چطوری', 'چه خبر']):
        bot.send_message(message.chat.id, "قربونت برم، من عالی‌ام و پرانرژی! آماده‌ای با هم یه کادوی فوق‌العاده انتخاب کنیم؟ 🌸", reply_markup=main_menu_keyboard())
    else:
        bot.send_message(message.chat.id, "پیام زیبای شما دریافت شد ✨\nلطفاً از دکمه‌های زیر برای انتخاب هدیه استفاده کنید:", reply_markup=main_menu_keyboard())

# هندلر کلیک دکمه‌ها
@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    data = call.data

    if data == "back_to_main":
        bot.edit_message_text("منوی اصلی کادوچی: 🎁", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=main_menu_keyboard())

    elif data == "flow_start":
        bot.edit_message_text("مناسبت این هدیه زیبا چیه؟ 🎉👇", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=occ_keyboard())

    elif data.startswith("occ:"):
        occ_code = data.split(":")[1]
        bot.edit_message_text("این هدیه قشنگ رو برای کدوم عزیزت می‌خوای تهیه کنی؟ ❤️", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=rel_keyboard(occ_code))

    elif data.startswith("rel:"):
        _, rel_code, occ_code = data.split(":")
        bot.edit_message_text("خدا حفظش کنه! دلبندتون توی چه رده سنی هست؟ 👶👇", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=age_keyboard(occ_code, rel_code))

    elif data.startswith("age:"):
        _, age_code, occ_code, rel_code = data.split(":")
        bot.edit_message_text("عالیه! دوست داری سبک هدیه بیشتر چطور باشه؟ 🎨👇", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=style_keyboard(occ_code, rel_code, age_code))

    elif data.startswith("sty:"):
        _, style_code, occ_code, rel_code, age_code = data.split(":")
        bot.edit_message_text("خیلی هم عالی! چقدر می‌خوای براش هزینه کنی؟ 💰👇", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=budget_keyboard(occ_code, rel_code, age_code, style_code))

    elif data.startswith("bud:"):
        _, bud_code, occ_code, rel_code, age_code, style_code = data.split(":")
        
        tips = {
            "u300": "• کتاب داستان تعاملی و برجسته\n• بازی کارتی فکری و تقویت تمرکز\n• جوراب و اکسسوری فانتزی\n• ست خمیر بازی یا رنگ‌آمیزی استاندارد",
            "300_700": "• پازل چوبی مگنتی و برج هوش\n• ست ماشین‌های نشکن یا فیگور شخصیت‌ها\n• چراغ خواب فانتزی سیلیکونی\n• لباس و تیشرت پنبه‌ای با طرح جذاب",
            "700_1m": "• ست لگو و ساختنی چندصد تکه برند\n• ماشین کنترلی شارژی آفرود\n• عروسک پولیشی وارداتی ضدحساسیت\n• ست کامل اسباب‌بازی مشاغل (پزشکی، آشپزی)",
            "1m_2m": "• اسکوتر چراغ‌دار تاشو با ست ایمنی\n• کیت آزمایشگاهی و میکروسکوپ نوجوان\n• چراغ‌خواب فضانورد کهکشانی پروژکتوری\n• ست لباس مجلسی شیک",
            "a2m": "• کوادکوپتر دوربین‌دار نوجوان\n• کنسول بازی پرتابل و گیم‌پد حرفه‌ای\n• تلسکوپ نجومی باکیفیت\n• پک هدیه لوکس VIP کادوچی با بسته‌بندی نفیس"
        }
        
        selected_tips = tips.get(bud_code, tips["300_700"])
        
        res = (
            "🎯 **پیشنهادهای طلایی کادوچی برای شما:**\n\n"
            f"{selected_tips}\n\n"
            "━━━━━━━━━━━━━━\n"
            "✨ کلیه بسته‌ها شامل **کادوپیچی رایگان + کارت تبریک اختصاصی** هستند.\n"
            "برای مشاهده عکس مدل‌ها و ثبت سفارش، با ما در ارتباط باشید:"
        )
        
        fin_kb = types.InlineKeyboardMarkup()
        fin_kb.add(types.InlineKeyboardButton("💬 ثبت سفارش و دیدن عکس‌ها در تلگرام", callback_data="support"))
        fin_kb.add(types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
        
        bot.edit_message_text(res, chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=fin_kb, parse_mode="Markdown")

    elif data == "guide_age":
        bot.edit_message_text("🍼 **راهنمای سنین:**\n• ۰ تا ۳ سال: تحریک حواس، ایمنی و تقویت عضلات\n• ۳ تا ۶ سال: تقویت خلاقیت و بازی‌های اجتماعی\n• ۶ سال به بالا: بازی‌های فکری، ورزشی و چالش‌های علمی", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("🔙 برگشت", callback_data="back_to_main")), parse_mode="Markdown")

    elif data == "about":
        bot.edit_message_text("ℹ️ **درباره کادوچی:**\nکادوچی، سامانه هوشمند خرید هدیه کودک و نوجوان با بهترین قیمت و ارسال سریع ❤️", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("🔙 برگشت", callback_data="back_to_main")), parse_mode="Markdown")

    elif data == "support":
        bot.edit_message_text("📞 **راه‌های ارتباطی:**\n\n👤 آیدی ادمین: @kadoochi_admin\n☎️ تلفن: 02833992514\nمنتظر پیام قشنگت هستیم! 🌸", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("🔙 برگشت", callback_data="back_to_main")), parse_mode="Markdown")

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)
