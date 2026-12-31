import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot
from telebot import types

# ---------------------------------------------------------
# ۱. سرور سلامت برای رندر (Render Health Check)
# ---------------------------------------------------------
class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b"Kadoochi Bot is alive and healthy!")

def run_health_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0', port), HealthCheckHandler)
    server.serve_forever()

threading.Thread(target=run_health_server, daemon=True).start()

# ---------------------------------------------------------
# ۲. تنظیمات ربات و ادمین
# ---------------------------------------------------------
TOKEN = os.environ.get("TELEBOT_TOKEN")
ADMIN_CHAT_ID = 329391970  # چت‌آیدی محمد جان

if not TOKEN:
    raise ValueError("TELEBOT_TOKEN یافت نشد!")

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

# اطلاعات حساب جهت واریز
CARD_NUMBER = "5041721047184594"
CARD_HOLDER = "محمد حسن هادی"

# حافظه موقت
user_data = {}

# ---------------------------------------------------------
# ۳. بانک محصولات همراه با لینک تصویر
# ---------------------------------------------------------
PRODUCTS = {
    "acc_1": {
        "title": "چراغ خواب میفی (سیلیکونی و شارژی)",
        "category": "اکسسوری و دکور اتاق",
        "age": "سیسمونی تا نوجوانی",
        "price": 540000,
        "image": "https://niniland-shop.com/wp-content/uploads/2023/10/miffy-night-light.jpg",
        "desc": "نور ملایم، قابل لمس و تغییر رنگ، آرامش‌بخش برای خواب مستقل کودک."
    },
    "fekri_1": {
        "title": "بازی فکری شارک",
        "category": "فکری و آموزشی",
        "age": "۵ تا ۹ سال",
        "price": 312000,
        "image": "https://fekragame.com/wp-content/uploads/2021/04/shark-game.jpg",
        "desc": "تقویت تمرکز، تصمیم‌گیری سریع و مهارت‌های حل مسئله در قالب مسابقه‌ای جذاب."
    },
    "fekri_2": {
        "title": "مکعب‌های قصه‌گویی",
        "category": "فکری و آموزشی",
        "age": "۴ تا ۱۰ سال",
        "price": 195000,
        "image": "https://fekragame.com/wp-content/uploads/2021/05/story-cubes.jpg",
        "desc": "تقویت تخیل، مهارت کلامی، خلاقیت و گسترش دایره واژگان کودک."
    },
    "toy_1": {
        "title": "ماشین کنترلی افرود صخره‌نورد",
        "category": "اسباب‌بازی و ماشین",
        "age": "۶ تا ۱۲ سال",
        "price": 850000,
        "image": "https://baradarantoy.ir/wp-content/uploads/2022/11/rc-car-rock-crawler.jpg",
        "desc": "تقویت هوش حرکتی، دقت دیداری و هماهنگی دست و چشم در محیط‌های مختلف."
    },
    "book_1": {
        "title": "مجموعه کتاب‌های مهارت‌های نردبان (۳ جلدی)",
        "category": "کتاب و مهارت‌های زندگی",
        "age": "۳ تا ۷ سال",
        "price": 220000,
        "image": "https://entesharat.com/wp-content/uploads/2022/08/nardeban-skills.jpg",
        "desc": "آموزش همدلی، حل اختلاف و خودآگاهی از طریق داستان‌های مصور و جذاب."
    }
}

# ---------------------------------------------------------
# ۴. دستور شروع و پیام خوش‌آمد رزا
# ---------------------------------------------------------
@bot.message_handler(commands=['start'])
def send_welcome(message):
    chat_id = message.chat.id
    user_data[chat_id] = {}

    text = (
        "سلام! من <b>رزا</b> هستم، مشاور تخصصی هدیه در <b>کادوچی</b> 🎁✨\n\n"
        "اینجا به شما کمک می‌کنم تا بر اساس سن و بودجه، "
        "بهترین و ماندگارترین هدیه را برای فرزند دلبندتان انتخاب کنید.\n\n"
        "برای شروع، لطفاً <b>رده سنی</b> کودک را مشخص کنید:"
    )

    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("👶 زیر ۳ سال (نوپا)", callback_data="age_under3"),
        types.InlineKeyboardButton("🧒 ۳ تا ۶ سال (پیش‌دبستانی)", callback_data="age_3to6"),
        types.InlineKeyboardButton("👦 ۶ تا ۹ سال (دبستان)", callback_data="age_6to9"),
        types.InlineKeyboardButton("🧑 بالای ۹ سال (نوجوان)", callback_data="age_over9")
    )
    bot.send_message(chat_id, text, reply_markup=markup)

# ---------------------------------------------------------
# ۵. مراحل مشاوره هوشمند
# ---------------------------------------------------------
@bot.callback_query_handler(func=lambda call: call.data.startswith("age_"))
def handle_age_selection(call):
    chat_id = call.message.chat.id
    user_data.setdefault(chat_id, {})["age"] = call.data
    bot.answer_callback_query(call.id)

    text = "خیلی عالی! حالا بگویید بودجه مورد نظرتان در چه حدودیه؟ 💰"
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("تا ۳۰۰ هزار تومان", callback_data="budget_low"),
        types.InlineKeyboardButton("۳۰۰ تا ۶۰۰ هزار تومان", callback_data="budget_mid"),
        types.InlineKeyboardButton("بالای ۶۰۰ هزار تومان", callback_data="budget_high"),
        types.InlineKeyboardButton("محدودیت بودجه ندارم", callback_data="budget_any")
    )
    bot.edit_message_text(text, chat_id=chat_id, message_id=call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("budget_"))
def handle_budget_selection(call):
    chat_id = call.message.chat.id
    user_data.setdefault(chat_id, {})["budget"] = call.data
    bot.answer_callback_query(call.id)

    text = "عالیه! مایلید چه سبک محصولی را در ویترین مشاهده کنید؟ 🌸"
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("🧩 بازی‌های فکری و آموزشی", callback_data="show_cat_fekri"),
        types.InlineKeyboardButton("🚗 اسباب‌بازی و ماشین", callback_data="show_cat_toy"),
        types.InlineKeyboardButton("🌙 چراغ خواب و اکسسوری اتاق", callback_data="show_cat_acc"),
        types.InlineKeyboardButton("📚 کتاب‌های رشد و مهارت", callback_data="show_cat_book")
    )
    bot.edit_message_text(text, chat_id=chat_id, message_id=call.message.message_id, reply_markup=markup)

# ---------------------------------------------------------
# ۶. نمایش ویترین با «عکس» و مشخصات کامل
# ---------------------------------------------------------
@bot.callback_query_handler(func=lambda call: call.data.startswith("show_cat_"))
def show_products_of_category(call):
    cat_key = call.data.replace("show_cat_", "")
    bot.answer_callback_query(call.id)

    category_map = {
        "fekri": "فکری و آموزشی",
        "toy": "اسباب‌بازی و ماشین",
        "acc": "اکسسوری و دکور اتاق",
        "book": "کتاب و مهارت‌های زندگی"
    }
    cat_name = category_map.get(cat_key, "")
    matching_products = {pid: p for pid, p in PRODUCTS.items() if p["category"] == cat_name}

    if not matching_products:
        bot.send_message(call.message.chat.id, "در حال حاضر محصولی در این دسته موجود نیست.")
        return

    bot.send_message(call.message.chat.id, f"🎁 <b>محصولات منتخب دسته {cat_name}:</b>")

    for pid, p in matching_products.items():
        caption = (
            f"🔹 <b>{p['title']}</b>\n"
            f"🎯 رده سنی: {p['age']}\n"
            f"💡 کاربرد: {p['desc']}\n\n"
            f"🏷 <b>قیمت: {p['price']:,} تومان</b>"
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🛒 انتخاب و ثبت سفارش", callback_data=f"order_prod_{pid}"))

        try:
            bot.send_photo(call.message.chat.id, p["image"], caption=caption, reply_markup=markup)
        except Exception:
            bot.send_message(call.message.chat.id, caption, reply_markup=markup)

# ---------------------------------------------------------
# ۷. فرآیند ثبت سفارش، صدور شماره کارت و دریافت فیش
# ---------------------------------------------------------
@bot.callback_query_handler(func=lambda call: call.data.startswith("order_prod_"))
def start_order_process(call):
    prod_id = call.data.replace("order_prod_", "")
    product = PRODUCTS.get(prod_id)

    if not product:
        bot.answer_callback_query(call.id, "محصول یافت نشد.")
        return

    chat_id = call.message.chat.id
    user_data.setdefault(chat_id, {})
    user_data[chat_id]["ordering_product"] = product
    user_data[chat_id]["order_step"] = "waiting_for_name"

    bot.answer_callback_query(call.id)
    text = (
        f"شما هدیه <b>{product['title']}</b> را انتخاب کردید 🌸\n\n"
        "مرحله ۱ از ۳: لطفاً <b>نام و نام خانوادگی خود</b> را ارسال کنید:"
    )
    bot.send_message(chat_id, text)

@bot.message_handler(func=lambda m: user_data.get(m.chat.id, {}).get("order_step") in ["waiting_for_name", "waiting_for_phone", "waiting_for_address"])
def handle_text_order_inputs(message):
    chat_id = message.chat.id
    step = user_data[chat_id].get("order_step")

    if step == "waiting_for_name":
        user_data[chat_id]["buyer_name"] = message.text.strip()
        user_data[chat_id]["order_step"] = "waiting_for_phone"
        bot.send_message(chat_id, "مرحله ۲ از ۳: لطفاً <b>شماره تماس</b> خود را وارد کنید:")

    elif step == "waiting_for_phone":
        user_data[chat_id]["buyer_phone"] = message.text.strip()
        user_data[chat_id]["order_step"] = "waiting_for_address"
        bot.send_message(chat_id, "مرحله ۳ از ۳: لطفاً <b>آدرس پستی دقیق و کد پستی</b> جهت ارسال را وارد کنید:")

    elif step == "waiting_for_address":
        user_data[chat_id]["buyer_address"] = message.text.strip()
        user_data[chat_id]["order_step"] = "waiting_for_receipt"

        prod = user_data[chat_id]["ordering_product"]

        invoice_text = (
            "📋 <b>پیش‌فاکتور نهایی سفارش:</b>\n"
            "━━━━━━━━━━━━━━━\n"
            f"🎁 <b>محصول:</b> {prod['title']}\n"
            f"💳 <b>مبلغ قابل پرداخت:</b> <code>{prod['price']:,}</code> تومان\n\n"
            "🏦 <b>اطلاعات پرداخت:</b>\n"
            f"شماره کارت: <code>{CARD_NUMBER}</code>\n"
            f"به نام: <b>{CARD_HOLDER}</b> (بانک رسالت)\n"
            "━━━━━━━━━━━━━━━\n"
            "📸 لطفاً پس از واریز، <b>تصویر فیش یا رسید پرداخت</b> را در همین چت ارسال فرمایید تا سفارش شما نهایی شود."
        )
        bot.send_message(chat_id, invoice_text)

@bot.message_handler(content_types=['photo'], func=lambda m: user_data.get(m.chat.id, {}).get("order_step") == "waiting_for_receipt")
def handle_receipt_photo(message):
    chat_id = message.chat.id
    user_data[chat_id]["order_step"] = None

    file_id = message.photo[-1].file_id

    prod = user_data[chat_id]["ordering_product"]
    name = user_data[chat_id]["buyer_name"]
    phone = user_data[chat_id]["buyer_phone"]
    address = user_data[chat_id]["buyer_address"]
    username = f"@{message.from_user.username}" if message.from_user.username else "ندارد"

    bot.send_message(
        chat_id,
        "✅ <b>فیش پرداختی شما دریافت شد!</b>\n\n"
        "همکاران ما در کادوچی پس از بررسی، پیامک تأیید ارسال و کد رهگیری پستی را خدمتتان ارسال خواهند کرد. ممنون از اعتماد شما 🌸"
    )

    admin_caption = (
        "🔔 <b>سفارش جدید پرداخت‌شده در کادوچی!</b>\n"
        "━━━━━━━━━━━━━━━\n"
        f"📦 <b>محصول:</b> {prod['title']}\n"
        f"💰 <b>مبلغ:</b> {prod['price']:,} تومان\n"
        f"👤 <b>مشتری:</b> {name} ({username})\n"
        f"📱 <b>شماره تماس:</b> <code>{phone}</code>\n"
        f"📍 <b>آدرس:</b> {address}\n"
        f"🆔 <b>شناسه تلگرام مشتری:</b> <code>{chat_id}</code>\n"
        "━━━━━━━━━━━━━━━\n"
        "📌 تصویر فیش واریزی در بالا پیوست شده است."
    )
    try:
        bot.send_photo(ADMIN_CHAT_ID, file_id, caption=admin_caption)
    except Exception as e:
        print(f"Error forwarding receipt to admin: {e}")

# ---------------------------------------------------------
# ۸. اجرای دائمی ربات
# ---------------------------------------------------------
if __name__ == "__main__":
    print("Kadoochi Bot is running with image & payment support...")
    bot.infinity_polling(skip_pending=True)
