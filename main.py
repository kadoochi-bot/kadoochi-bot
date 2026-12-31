import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot
from telebot import types

TOKEN = os.environ.get('TELEBOT_TOKEN')
if not TOKEN:
    raise ValueError("TELEBOT_TOKEN is not set in environment variables!")

bot = telebot.TeleBot(TOKEN)

# سرور ساختگی برای تایید سلامت در رندر
class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

def run_health_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    server.serve_forever()

# ۱. منوی اصلی
def main_menu_keyboard():
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton("🎁 انتخاب هوشمند کادو (شروع)", callback_data="flow_start")
    b2 = types.InlineKeyboardButton("👶 راهنمای سنین", callback_data="guide_age")
    b3 = types.InlineKeyboardButton("📞 تماس و سفارش", callback_data="support")
    b4 = types.InlineKeyboardButton("ℹ️ درباره کادوچی", callback_data="about")
    keyboard.add(b1)
    keyboard.add(b2, b3)
    keyboard.add(b4)
    return keyboard

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = (
        "سلام دوست مهربونم! به کادوچی خوش اومدی ✨🎁\n\n"
        "من اینجام تا با چند تا سوال ساده و متناسب با بودجه‌ت، بهترین کادو رو بهت معرفی کنم.\n\n"
        "بریم شروع کنیم؟ 👇"
    )
    bot.send_message(message.chat.id, text, reply_markup=main_menu_keyboard())

# هندلر کلیک روی دکمه‌ها
@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    data = call.data

    if data == "back_to_main":
        text = "به منوی اصلی کادوچی خوش اومدی! چطور می‌تونم کمکت کنم؟"
        bot.edit_message_text(text, chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=main_menu_keyboard())

    # شروع انتخاب کادو: گام ۱ (مناسبت)
    elif data == "flow_start":
        kb = types.InlineKeyboardMarkup(row_width=2)
        b1 = types.InlineKeyboardButton("🎂 جشن تولد", callback_data="occ_birthday")
        b2 = types.InlineKeyboardButton("🎒 هدیه مدرسه و تشویقی", callback_data="occ_school")
        b3 = types.InlineKeyboardButton("🍼 سیسمونی و نوزادی", callback_data="occ_baby")
        b4 = types.InlineKeyboardButton("✨ مناسبت‌های دیگر", callback_data="occ_other")
        back = types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main")
        kb.add(b1, b2)
        kb.add(b3, b4)
        kb.add(back)
        bot.edit_message_text("مناسبت این هدیه زیبا چیه؟ 🎉", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=kb)

    # گام ۲: دریافت‌کننده
    elif data.startswith("occ_"):
        kb = types.InlineKeyboardMarkup(row_width=2)
        b1 = types.InlineKeyboardButton("👦 گل‌پسر", callback_data="rec_boy")
        b2 = types.InlineKeyboardButton("👧 دختر نازم", callback_data="rec_girl")
        b3 = types.InlineKeyboardButton("👶 نوزاد", callback_data="rec_infant")
        b4 = types.InlineKeyboardButton("🎁 فرقی نداره / مشترک", callback_data="rec_any")
        back = types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main")
        kb.add(b1, b2)
        kb.add(b3, b4)
        kb.add(back)
        bot.edit_message_text("این کادوی قشنگ رو برای کی می‌خوای بگیری؟ 🎈", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=kb)

    # گام ۳: رده سنی
    elif data.startswith("rec_"):
        kb = types.InlineKeyboardMarkup(row_width=2)
        b1 = types.InlineKeyboardButton("🍼 ۰ تا ۱ سال (نوزادی)", callback_data="age_0_1")
        b2 = types.InlineKeyboardButton("🧸 ۱ تا ۳ سال (نوپا)", callback_data="age_1_3")
        b3 = types.InlineKeyboardButton("🎨 ۳ تا ۶ سال (خردسال)", callback_data="age_3_6")
        b4 = types.InlineKeyboardButton("🚀 ۶ تا ۱۰ سال (کودک)", callback_data="age_6_10")
        b5 = types.InlineKeyboardButton("🎧 ۱۰ سال به بالا (نوجوان)", callback_data="age_10_plus")
        back = types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main")
        kb.add(b1, b2)
        kb.add(b3, b4)
        kb.add(b5)
        kb.add(back)
        bot.edit_message_text("سن گل‌مون چقدره؟ 🎂", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=kb)

    # گام ۴: سبک هدیه
    elif data.startswith("age_"):
        kb = types.InlineKeyboardMarkup(row_width=2)
        b1 = types.InlineKeyboardButton("🧩 بازی فکری و آموزشی", callback_data="sty_edu")
        b2 = types.InlineKeyboardButton("🚗 اسباب‌بازی و سرگرمی", callback_data="sty_toy")
        b3 = types.InlineKeyboardButton("💡 چراغ‌خواب و فانتزی", callback_data="sty_room")
        b4 = types.InlineKeyboardButton("👕 لباس و پوشاک شیک", callback_data="sty_cloth")
        back = types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main")
        kb.add(b1, b2)
        kb.add(b3, b4)
        kb.add(back)
        bot.edit_message_text("دوست داری هدیه‌ت تو چه سبکی باشه؟ 🎯", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=kb)

    # گام ۵: بودجه
    elif data.startswith("sty_"):
        kb = types.InlineKeyboardMarkup(row_width=2)
        b1 = types.InlineKeyboardButton("💰 تا ۳۰۰ هزار تومان", callback_data="bud_300")
        b2 = types.InlineKeyboardButton("💰 ۳۰۰ تا ۷۰۰ هزار تومان", callback_data="bud_700")
        b3 = types.InlineKeyboardButton("💰 ۷۰۰ تا ۱.۵ میلیون", callback_data="bud_1500")
        b4 = types.InlineKeyboardButton("💎 بالای ۱.۵ میلیون تومان", callback_data="bud_max")
        back = types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main")
        kb.add(b1, b2)
        kb.add(b3, b4)
        kb.add(back)
        bot.edit_message_text("حدود بودجه‌ت برای این هدیه چقدره؟ 💳", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=kb)

    # نتیجه نهایی
    elif data.startswith("bud_"):
        res = (
            "🎯 پیشنهادهای طلایی کادوچی برای شما:\n\n"
            "• پازل چوبی مگنتی و برج هوش (تقویت تمرکز و هوش فضایی)\n"
            "• ست ماشین‌های نشکن یا فیگورهای جذاب (هماهنگی دست و چشم)\n"
            "• چراغ خواب فانتزی سیلیکونی (خواب آرام و بدون استرس)\n"
            "• ست بازی فکری تعاملی (پرورش خلاقیت و مهارت کلامی)\n\n"
            "──────────────────\n"
            "✨ کلیه بسته‌ها شامل کادوپیچی رایگان + کارت تبریک اختصاصی هستند.\n"
            "برای مشاهده عکس مدل‌ها و ثبت سفارش، با ما در ارتباط باشید:"
        )
        fin_kb = types.InlineKeyboardMarkup(row_width=1)
        b_order = types.InlineKeyboardButton("💬 ثبت سفارش و دیدن عکس‌ها در تلگرام", url="https://t.me/kadoochi_admin")
        b_back = types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main")
        fin_kb.add(b_order, b_back)
        bot.edit_message_text(res, chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=fin_kb)

    # دکمه راهنمای سنین
    elif data == "guide_age":
        text = (
            "👶 راهنمای جامع انتخاب هدیه بر اساس سن در کادوچی:\n\n"
            "🍼 ۰ تا ۱ سال: تمرکز بر تحریک حواس، ایمنی، دندان‌گیر و چراغ‌خواب‌های آرامش‌بخش\n"
            "🧸 ۱ تا ۳ سال: تقویت عضلات دست، تعادل، برج‌های هوش و ماشین‌های نشکن\n"
            "🎨 ۳ تا ۶ سال: تقویت خلاقیت، بازی‌های وانمودی، پازل‌های چوبی و قصه‌پردازی\n"
            "🚀 ۶ سال به بالا: بازی‌های فکری استراتژیک، لگو، دست‌ورزی و ابزارهای مهارتی"
        )
        kb = types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
        bot.edit_message_text(text, chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=kb)

    # دکمه درباره کادوچی
    elif data == "about":
        text = (
            "ℹ️ درباره کادوچی:\n\n"
            "کادوچی، سامانه هوشمند خرید هدیه کودک و نوجوان با بهترین قیمت، بسته‌بندی کادویی شیک رایگان و ارسال سریع به سراسر ایران است ❤️"
        )
        kb = types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
        bot.edit_message_text(text, chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=kb)

    # دکمه پشتیبانی و سفارش
    elif data == "support":
        text = (
            "📞 راه‌های ارتباطی با کادوچی:\n\n"
            "👤 آیدی ادمین پشتیبانی و ثبت سفارش:\n@kadoochi_admin\n\n"
            "☎️ تلفن تماس: 02833992514\n\n"
            "مشتاقانه منتظر پیام قشنگت هستیم! 🌸"
        )
        kb = types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
        bot.edit_message_text(text, chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=kb)

# پاسخ متنی معمولی
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    text = (
        "سلام دوست خوبم! 🌸\n"
        "برای انتخاب سریع و راحت کادو، لطفاً از دکمه‌های زیر استفاده کن یا دستور /start رو ارسال کن."
    )
    bot.reply_to(message, text, reply_markup=main_menu_keyboard())

if __name__ == '__main__':
    # روشن کردن سرور پورت برای رندر
    threading.Thread(target=run_health_server, daemon=True).start()
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)
