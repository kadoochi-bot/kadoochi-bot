import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot
from telebot import types

# ---------------------------------------------------------
# ۱. سرور سلامت برای پایدار ماندن روی رندر (Render Health Check)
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
ADMIN_CHAT_ID = 329391970  # چت‌آیدی اختصاصی محمد جان

if not TOKEN:
    raise ValueError("TELEBOT_TOKEN یافت نشد! لطفاً در متغیرهای رندر تنظیم کنید.")

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")

# حافظه موقت برای جریان مشاوره و ثبت سفارش کاربران
user_data = {}

# ---------------------------------------------------------
# ۳. بانک محصولات کادوچی (کاتالوگ اولیه و تست‌شده)
# ---------------------------------------------------------
PRODUCTS = {
    # بازی‌های فکری و آموزشی
    "fekri_1": {
        "title": "بازی فکری شارک",
        "category": "فکری و آموزشی",
        "age": "۵ تا ۹ سال",
        "price": 312000,
        "desc": "تقویت تمرکز، تصمیم‌گیری سریع و مهارت‌های حل مسئله در قالب مسابقه‌ای جذاب."
    },
    "fekri_2": {
        "title": "مکعب‌های قصه‌گویی",
        "category": "فکری و آموزشی",
        "age": "۴ تا ۱۰ سال",
        "price": 195000,
        "desc": "تقویت تخیل، مهارت کلامی، خلاقیت و گسترش دایره واژگان کودک."
    },
    "fekri_3": {
        "title": "کوبه ماهی و بلز",
        "category": "فکری و آموزشی",
        "age": "۱ تا ۳ سال",
        "price": 285000,
        "desc": "تقویت هماهنگی چشم و دست و تحریک شنوایی و ریتم‌شناسی کودک."
    },
    # اسباب‌بازی و ماشین
    "toy_1": {
        "title": "ماشین کنترلی افرود صخره‌نورد",
        "category": "اسباب‌بازی و ماشین",
        "age": "۶ تا ۱۲ سال",
        "price": 850000,
        "desc": "تقویت هوش حرکتی، دقت دیداری و هماهنگی دست و چشم در محیط‌های مختلف."
    },
    "toy_2": {
        "title": "عروسک پولیشی خرس مهربان",
        "category": "اسباب‌بازی و ماشین",
        "age": "همه سنین",
        "price": 420000,
        "desc": "فوق‌العاده نرم، ضدحساسیت، همبازی آرامش‌بخش و عالی برای رشد عاطفی کودک."
    },
    # اکسسوری و دکور اتاق
    "acc_1": {
        "title": "چراغ خواب میفی (سیلیکونی و شارژی)",
        "category": "اکسسوری و دکور اتاق",
        "age": "سیسمونی تا نوجوانی",
        "price": 540000,
        "desc": "نور ملایم، قابل لمس و تغییر رنگ، آرامش‌بخش برای خواب مستقل کودک."
    },
    # کتاب کودک
    "book_1": {
        "title": "مجموعه کتاب‌های مهارت‌های نردبان (۳ جلدی)",
        "category": "کتاب و مهارت‌های زندگی",
        "age": "۳ تا ۷ سال",
        "price": 220000,
        "desc": "آموزش همدلی، حل اختلاف و خودآگاهی از طریق داستان‌های مصور و جذاب."
    }
}

# ---------------------------------------------------------
# ۴. دستور شروع و پیام خوش‌آمد رزا
# ---------------------------------------------------------
@bot.message_handler(commands=['start'])
def send_welcome(message):
    chat_id = message.chat.id
    user_data[chat_id] = {}  # پاکسازی اطلاعات قبلی کاربر

    text = (
        "سلام! من <b>رزا</b> هستم، مشاور تخصصی هدیه در <b>کادوچی</b> 🎁✨\n\n"
        "اینجا به شما کمک می‌کنم تا بر اساس سن، بودجه و علایق، "
        "بهترین و ماندگارترین هدیه را برای فرزند دلبندتان انتخاب کنید.\n\n"
        "برای شروع مشاوره، لطفاً <b>رده سنی</b> کودک را مشخص کنید:"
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
# ۵. هندلر مراحل مشاوره هوشمند (Wizard)
# ---------------------------------------------------------
@bot.callback_query_handler(func=lambda call: call.data.startswith("age_"))
def handle_age_selection(call):
    chat_id = call.message.chat.id
    user_data.setdefault(chat_id, {})["age"] = call.data

    bot.answer_callback_query(call.id)
    text = "خیلی عالی! حالا بگویید بودجه مورد نظرتان برای هدیه در چه حدودیه؟ 💰"

    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("تا ۳۰۰ هزار تومان", callback_data="budget_low"),
        types.InlineKeyboardButton("۳۰۰ تا ۶۰۰ هزار تومان", callback_data="budget_mid"),
        types.InlineKeyboardButton("بالای ۶۰۰ هزار تومان", callback_data="budget_high"),
        types.InlineKeyboardButton("محدودیت بودجه ندارم (بهترین گزینه‌ها)", callback_data="budget_any")
    )
    bot.edit_message_text(text, chat_id=chat_id, message_id=call.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("budget_"))
def handle_budget_selection(call):
    chat_id = call.message.chat.id
    user_data.setdefault(chat_id, {})["budget"] = call.data

    bot.answer_callback_query(call.id)
    text = (
        "عالیه! مشاوره آماده است 🌸\n\n"
        "لطفاً انتخاب کنید ترجیح می‌دهید چه نوع هدیه‌ای را در ویترین مشاهده کنید؟"
    )

    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("🧩 بازی‌های فکری و آموزشی", callback_data="show_cat_fekri"),
        types.InlineKeyboardButton("🚗 اسباب‌بازی و عروسک", callback_data="show_cat_toy"),
        types.InlineKeyboardButton("🌙 چراغ خواب و اکسسوری اتاق", callback_data="show_cat_acc"),
        types.InlineKeyboardButton("📚 کتاب‌های رشد و مهارت", callback_data="show_cat_book")
    )
    bot.edit_message_text(text, chat_id=chat_id, message_id=call.message.message_id, reply_markup=markup)

# ---------------------------------------------------------
# ۶. اتصال مستقیم به ویترین محصولات
# ---------------------------------------------------------
@bot.callback_query_handler(func=lambda call: call.data.startswith("show_cat_"))
def show_products_of_category(call):
    cat_key = call.data.replace("show_cat_", "")
    bot.answer_callback_query(call.id)

    # فیلتر کردن محصولات بر اساس دسته‌بندی انتخابی
    category_map = {
        "fekri": "فکری و آموزشی",
        "toy": "اسباب‌بازی و ماشین",
        "acc": "اکسسوری و دکور اتاق",
        "book": "کتاب و مهارت‌های زندگی"
    }
    cat_name = category_map.get(cat_key, "")

    matching_products = {pid: p for pid, p in PRODUCTS.items() if p["category"] == cat_name}

    if not matching_products:
        bot.send_message(call.message.chat.id, "در این دسته‌بندی در حال حاضر محصولی بارگذاری نشده است.")
        return

    bot.send_message(
        call.message.chat.id,
        f"🎁 <b>ویترین محصولات دسته‌بندی: {cat_name}</b>\n\nهر محصولی که مد نظرتان بود را انتخاب کنید تا مشخصات کامل و ثبت سفارش را ببینید:"
    )

    for pid, p in matching_products.items():
        msg_text = (
            f"🔹 <b>{p['title']}</b>\n"
            f"🎯 رده سنی: {p['age']}\n"
            f"💡 مزیت: {p['desc']}\n"
            f"🏷 <b>قیمت نهایی: {p['price']:,} تومان</b>"
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(f"🛒 انتخاب و ثبت سفارش", callback_data=f"order_prod_{pid}"))
        bot.send_message(call.message.chat.id, msg_text, reply_markup=markup)

# ---------------------------------------------------------
# ۷. ثبت سفارش و دریافت اطلاعات خریدار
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
        f"شما محصول <b>{product['title']}</b> (مبلغ: {product['price']:,} تومان) را انتخاب کردید 🌸\n\n"
        "برای ثبت نهایی سفارش، لطفاً <b>نام و نام خانوادگی خود</b> را بنویسید و ارسال کنید:"
    )
    bot.send_message(chat_id, text)

# دریافت مشخصات مرحله‌به‌مرحله به صورت متنی
@bot.message_handler(func=lambda m: user_data.get(m.chat.id, {}).get("order_step") is not None)
def handle_order_inputs(message):
    chat_id = message.chat.id
    step = user_data[chat_id].get("order_step")

    if step == "waiting_for_name":
        user_data[chat_id]["buyer_name"] = message.text.strip()
        user_data[chat_id]["order_step"] = "waiting_for_phone"
        bot.send_message(chat_id, "متشکرم! لطفاً <b>شماره تماس</b> همراه خود را جهت هماهنگی بفرستید:")

    elif step == "waiting_for_phone":
        user_data[chat_id]["buyer_phone"] = message.text.strip()
        user_data[chat_id]["order_step"] = "waiting_for_address"
        bot.send_message(chat_id, "عالیه! در نهایت لطفاً <b>شهر و آدرس پستی دقیق</b> جهت ارسال را بنویسید:")

    elif step == "waiting_for_address":
        user_data[chat_id]["buyer_address"] = message.text.strip()
        user_data[chat_id]["order_step"] = None  # پایان دریافت ورودی‌ها

        prod = user_data[chat_id]["ordering_product"]
        name = user_data[chat_id]["buyer_name"]
        phone = user_data[chat_id]["buyer_phone"]
        address = user_data[chat_id]["buyer_address"]
        username = f"@{message.from_user.username}" if message.from_user.username else "ندارد"

        # پیام تایید برای مشتری
        confirm_text = (
            "🎉 <b>سفارش شما با موفقیت در کادوچی ثبت شد!</b>\n\n"
            f"📦 <b>محصول:</b> {prod['title']}\n"
            f"💰 <b>مبلغ قابل پرداخت:</b> {prod['price']:,} تومان\n"
            f"👤 <b>نام تحویل‌گیرنده:</b> {name}\n"
            f"📱 <b>شماره تماس:</b> {phone}\n"
            f"📍 <b>آدرس:</b> {address}\n\n"
            "پشتیبانی کادوچی به زودی جهت هماهنگی نهایی و ارسال بسته با شما تماس خواهد گرفت. سپاس از اعتماد شما 🌸"
        )
        bot.send_message(chat_id, confirm_text)

        # ارسال در لحظه برای ادمین (محمد جان)
        admin_alert = (
            "🔔 <b>سفارش جدید در کادوچی دریافت شد!</b>\n"
            "━━━━━━━━━━━━━━━\n"
            f"📦 <b>محصول:</b> {prod['title']}\n"
            f"💵 <b>مبلغ:</b> {prod['price']:,} تومان\n"
            f"👤 <b>مشتری:</b> {name} ({username})\n"
            f"📱 <b>شماره تماس:</b> <code>{phone}</code>\n"
            f"📍 <b>آدرس:</b> {address}\n"
            f"🆔 <b>شناسه کاربر:</b> <code>{chat_id}</code>\n"
            "━━━━━━━━━━━━━━━\n"
            " لطفاً جهت تایید فاکتور و ارسال سفارش با مشتری هماهنگ کنید."
        )
        try:
            bot.send_message(ADMIN_CHAT_ID, admin_alert)
        except Exception as e:
            print(f"Error sending to admin: {e}")

# ---------------------------------------------------------
# ۸. اجرای Polling
# ---------------------------------------------------------
if __name__ == "__main__":
    print("Kadoochi Bot is running...")
    bot.infinity_polling(skip_pending=True)
