import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot
from telebot import types

# سرور سلامت برای Render جهت جلوگیری از ارور پورت و تایم‌اوت
class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Kadoochi Bot is running smoothly!")

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

def run_health_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    server.serve_forever()

# خواندن توکن از متغیرهای محیطی Render
TOKEN = os.environ.get("TELEBOT_TOKEN")
if not TOKEN:
    raise ValueError("TELEBOT_TOKEN یافت نشد! لطفاً در Environment رندر تنظیم کنید.")

bot = telebot.TeleBot(TOKEN)

# داده‌های کاتالوگ موقت بر اساس مراجع (قیمت‌ها با احتساب ۳۰٪ سود محاسبه شده‌اند)
CATALOG = {
    "cat_intellectual": {
        "title": "🧠 بازی‌های فکری و آموزشی (آوای باران)",
        "desc": "تقویت تفکر منطقی، هوش هیجانی، حل مسئله و مهارت‌های ارتباطی",
        "items": [
            {
                "id": "int_1",
                "name": "بازی فکری شارک",
                "age": "بالای ۶ سال",
                "skills": "تفکر استراتژیک، تمرکز دیداری، تصمیم‌گیری سریع",
                "ref_site": "آوای باران",
                "base_price": 240000,
                "final_price": 312000,
            },
            {
                "id": "int_2",
                "name": "مکعب‌های قصه‌گویی ۱ (نهالک)",
                "age": "بالای ۵ سال",
                "skills": "پرورش قوه تخیل، هوش کلامی، خلاقیت در داستان‌سرایی",
                "ref_site": "آوای باران",
                "base_price": 180000,
                "final_price": 234000,
            },
            {
                "id": "int_3",
                "name": "کارت پازل آموزشی مشاغل جعبه‌ای",
                "age": "۳ تا ۶ سال",
                "skills": "شناخت محیط پیرامون، تقویت واژگان، دست‌ورزی و تطبیق",
                "ref_site": "آوای باران",
                "base_price": 110000,
                "final_price": 143000,
            }
        ]
    },
    "cat_motor": {
        "title": "🧩 بازی‌های ساختنی و حرکتی (آوای باران)",
        "desc": "هماهنگی چشم و دست، درک علت و معلول و تقویت عضلات ظریف",
        "items": [
            {
                "id": "mot_1",
                "name": "کوبه ماهی سنجاقک",
                "age": "۱ تا ۳ سال",
                "skills": "تقویت عضلات دست، تخلیه هیجان، هماهنگی حسی-حرکتی",
                "ref_site": "آوای باران",
                "base_price": 160000,
                "final_price": 208000,
            },
            {
                "id": "mot_2",
                "name": "برج قورباغه مهارتی",
                "age": "۱ تا ۳ سال",
                "skills": "شناخت رنگ‌ها و اندازه‌ها، توالی منطقی و تعقیب چشمی",
                "ref_site": "آوای باران",
                "base_price": 140000,
                "final_price": 182000,
            }
        ]
    },
    "cat_cars": {
        "title": "🏎 ماشین، وسایل نقلیه و عروسک (پخش برادران)",
        "desc": "تقویت هوش هیجانی، بازی نمادین و عکس‌العمل سریع",
        "items": [
            {
                "id": "car_1",
                "name": "ماشین آفرود کنترلی ۴ کانال",
                "age": "بالای ۶ سال",
                "skills": "جهت‌یابی، درک مکانیکی، تقویت واکنش سریع",
                "ref_site": "پخش برادران",
                "base_price": 750000,
                "final_price": 975000,
            },
            {
                "id": "car_2",
                "name": "ست عروسک پولیشی نرم و ضدحساسیت",
                "age": "همه سنین",
                "skills": "تقویت حس همدلی، آرامش‌بخشی و هوش عاطفی",
                "ref_site": "پخش برادران",
                "base_price": 280000,
                "final_price": 364000,
            }
        ]
    },
    "cat_accessory": {
        "title": "🧸 اکسسوری و اتاق کودک (نی‌نی‌لند)",
        "desc": "آرامش محیط خواب، زیبایی اتاق و تجهیزات بهداشتی",
        "items": [
            {
                "id": "acc_1",
                "name": "چراغ خواب سیلیکونی طرح خرگوش میفی",
                "age": "نوزاد تا کودک",
                "skills": "کاهش ترس از تاریکی، ایجاد خواب آرام و امن",
                "ref_site": "نی‌نی‌لند",
                "base_price": 1625000,
                "final_price": 2112500,
            },
            {
                "id": "acc_2",
                "name": "متر اندازه‌گیری قد طرح حیوانات جنگل",
                "age": "۱ تا ۱۰ سال",
                "skills": "ایجاد انگیزه رشد فردی و زیبایی بصری اتاق",
                "ref_site": "نی‌نی‌لند",
                "base_price": 1044000,
                "final_price": 1357000,
            }
        ]
    },
    "cat_books": {
        "title": "📚 کتاب‌های کودک و مهارت زندگی (انتشارات نردبان)",
        "desc": "آموزش مهارت‌های اجتماعی، کنترل هیجانات و سواد خواندن",
        "items": [
            {
                "id": "bok_1",
                "name": "مجموعه خیلی چیزها بلدم (۱۴ مهارت زندگی در ۷ کتاب)",
                "age": "۳ سال به بالا",
                "skills": "استقلال فردی، مسئولیت‌پذیری و کنترل احساسات",
                "ref_site": "انتشارات نردبان",
                "base_price": 980000,
                "final_price": 1274000,
            }
        ]
    }
}

def get_main_menu_markup():
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("🧠 بازی‌های فکری و آموزشی", callback_data="cat_intellectual")
    btn2 = types.InlineKeyboardButton("🧩 بازی‌های ساختنی و حرکتی", callback_data="cat_motor")
    btn3 = types.InlineKeyboardButton("🏎 ماشین کنترلی و عروسک", callback_data="cat_cars")
    btn4 = types.InlineKeyboardButton("🧸 اکسسوری و اتاق کودک", callback_data="cat_accessory")
    btn5 = types.InlineKeyboardButton("📚 کتاب کودک و مهارت زندگی", callback_data="cat_books")
    btn_info = types.InlineKeyboardButton("📞 تماس و پشتیبانی کادوچی", callback_data="contact_info")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn_info)
    return markup

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "سلام و درود! 🌸 به فروشگاه تخصصی کادوچی خوش آمدید.\n\n"
        "ما بهترین هدایا و بازی‌های رشد‌محور کودکان را گلچین کرده‌ایم تا همراه رشد هوش و نشاط فرزند دلبندتان باشیم.\n\n"
        "لطفاً یکی از دسته‌بندی‌های زیر را انتخاب کنید:"
    )
    bot.send_message(message.chat.id, welcome_text, reply_markup=get_main_menu_markup())

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == "main_menu":
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text="دسته‌بندی مورد نظر خود را انتخاب کنید:",
            reply_markup=get_main_menu_markup()
        )
    elif call.data == "contact_info":
        contact_text = (
            "✨ پشتیبانی و سفارش اختصاصی کادوچی ✨\n\n"
            "👤 آیدی پشتیبانی: @kadoochi_admin\n"
            "📞 شماره تماس مستقیم: 02833992514\n\n"
            "ساعات پاسخگویی: همه‌روزه از ۹ صبح تا ۹ شب"
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="main_menu"))
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=contact_text,
            reply_markup=markup
        )
    elif call.data in CATALOG:
        category = CATALOG[call.data]
        text_lines = [f"{category['title']}\n🎯 هدف رشد: {category['desc']}\n"]
        text_lines.append("────────────────────")
        
        for item in category["items"]:
            text_lines.append(f"🔹 {item['name']}")
            text_lines.append(f"▫️ رده سنی: {item['age']}")
            text_lines.append(f"▫️ مهارت‌های تقویتی: {item['skills']}")
            text_lines.append(f"💰 قیمت کادوچی: {item['final_price']:,} تومان\n")

        text_lines.append("جهت ثبت سفارش یا دریافت مشاوره با پشتیبانی تماس بگیرید.")
        
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("💬 ثبت سفارش در پشتیبانی", url="https://t.me/kadoochi_admin"),
            types.InlineKeyboardButton("🔙 بازگشت به دسته‌ها", callback_data="main_menu")
        )
        
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text="\n".join(text_lines),
            reply_markup=markup
        )

if __name__ == "__main__":
    # اجرای وب‌سرور لیسنر در پس‌زمینه
    server_thread = threading.Thread(target=run_health_server, daemon=True)
    server_thread.start()
    print("Health check server started on port 8080.")

    # اجرای پولینگ تلگرام
    print("Kadoochi bot polling started...")
    bot.infinity_polling(skip_pending=True)
