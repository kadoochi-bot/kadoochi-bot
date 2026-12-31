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

# اطلاعات حساب جهت واریز و هزینه ارسال
CARD_NUMBER = "5041721047184594"
CARD_HOLDER = "محمد حسن هادی"
SHIPPING_COST = 50000  # هزینه ثابت ارسال (تومان)

# حافظه موقت
user_data = {}

# ---------------------------------------------------------
# ۳. بانک محصولات همراه با لینک تصویر معتبر
# ---------------------------------------------------------
PRODUCTS = {
    "acc_1": {
        "title": "چراغ خواب میفی (سیلیکونی و شارژی)",
        "category": "اکسسوری و دکور اتاق",
        "age": "سیسمونی تا نوجوانی",
        "price": 540000,
        "image": "https://images.unsplash.com/photo-1513519245088-0e12902e5a38?q=80&w=600&auto=format&fit=crop",
        "desc": "نور ملایم، قابل لمس و تغییر رنگ، آرامش‌بخش برای خواب مستقل کودک."
    },
    "fekri_1": {
        "title": "بازی فکری شارک",
        "category": "فکری و آموزشی",
        "age": "۵ تا ۹ سال",
        "price": 312000,
        "image": "https://images.unsplash.com/photo-1610890716171-6b1bb98ffd09?q=80&w=600&auto=format&fit=crop",
        "desc": "تقویت تمرکز، تصمیم‌گیری سریع و مهارت‌های حل مسئله در قالب مسابقه‌ای جذاب."
    },
    "fekri_2": {
        "title": "مکعب‌های قصه‌گویی",
        "category": "فکری و آموزشی",
        "age": "۴ تا ۱۰ سال",
        "price": 195000,
        "image": "https://images.unsplash.com/photo-1587654780291-39c9404d746b?q=80&w=600&auto=format&fit=crop",
        "desc": "تقویت تخیل، مهارت کلامی، خلاقیت و گسترش دایره واژگان کودک."
    },
    "toy_1": {
        "title": "ماشین کنترلی افرود صخره‌نورد",
        "category": "اسباب‌بازی و ماشین",
        "age": "۶ تا ۱۲ سال",
        "price": 850000,
        "image": "https://images.unsplash.com/photo-1594787318286-3d835c1d207f?q=80&w=600&auto=format&fit=crop",
        "desc": "تقویت هوش حرکتی، دقت دیداری و هماهنگی دست و چشم در محیط‌های مختلف."
    },
    "book_1": {
        "title": "مجموعه کتاب‌های مهارت‌های نردبان (۳ جلدی)",
        "category": "کتاب و مهارت‌های زندگی",
        "age": "۳ تا ۷ سال",
        "price": 220000,
        "image": "https://images.unsplash.com/photo-1512820790803-83ca734da794?q=80&w=600&auto=format&fit=crop",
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
# ۶. نمایش ویترین با عکس و مشخصات کامل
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
            f"🏷 <b>قیمت کالا: {p['price']:,} تومان</b>"
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🛒 انتخاب و ثبت سفارش", callback_data=f"order_prod_{pid}"))

        try:
            bot.send_photo(call.message.chat.id, p["image"], caption=caption, reply_markup=markup)
        except Exception:
            bot.send_message(call.message.chat.id, caption, reply_markup=markup)

# ---------------------------------------------------------
# ۷. فرآیند ثبت سفارش، صدور پیش‌فاکتور با هزینه ارسال و دریافت فیش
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
        total_price = prod['price'] + SHIPPING_COST

        # ذخیره مبلغ کل برای تطبیق‌های بعدی
        user_data[chat_id]["total_price"] = total_price

        invoice_text = (
            "📋 <b>پیش‌فاکتور نهایی سفارش کادوچی:</b>\n"
            "━━━━━━━━━━━━━━━\n"
            f"🎁 <b>محصول:</b> {prod['title']}\n"
            f"🏷 <b>قیمت کالا:</b> <code>{prod['price']:,}</code> تومان\n"
            f"📦 <b>هزینه ارسال پستی:</b> <code>{SHIPPING_COST:,}</code> تومان\n"
            f"💰 <b>مبلغ قابل پرداخت (مجموع):</b> <code>{total_price:,}</code> تومان\n\n"
            "🏦 <b>اطلاعات پرداخت:</b>\n"
            f"شماره کارت: <code>{CARD_NUMBER}</code>\n"
            f"به نام: <b>{CARD_HOLDER}</b> (بانک رسالت)\n"
            "━━━━━━━━━━━━━━━\n"
            "📸 لطفاً مبلغ فوق را واریز کرده و <b>تصویر فیش یا رسید پرداخت</b> را در همین چت ارسال فرمایید تا سفارش شما تأیید و ثبت نهایی شود."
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
    total_price = user_data[chat_id].get("total_price", prod['price'] + SHIPPING_COST)
    username = f"@{message.from_user.username}" if message.from_user.username else "ندارد"

    bot.send_message(
        chat_id,
        "✅ <b>فیش پرداختی شما با موفقیت دریافت شد!</b>\n\n"
        "همکاران ما در کادوچی مبلغ فیش را با فاکتور مطابقت داده و پس از تأیید، پیامک ثبت سفارش و کد رهگیری پستی را خدمتتان ارسال خواهند کرد. ممنون از اعتماد شما 🌸"
    )

    admin_caption = (
        "🔔 <b>سفارش جدید پرداخت‌شده در کادوچی!</b>\n"
        "━━━━━━━━━━━━━━━\n"
        f"📦 <b>محصول:</b> {prod['title']}\n"
        f"🏷 <b>قیمت کالا:</b> {prod['price']:,} تومان\n"
        f"📦 <b>هزینه ارسال:</b> {SHIPPING_COST:,} تومان\n"
        f"💰 <b>مبلغ کل فاکتور:</b> <code>{total_price:,} تومان</code>\n"
        f"👤 <b>مشتری:</b> {name} ({username})\n"
        f"📱 <b>شماره تماس:</b> <code>{phone}</code>\n"
        f"📍 <b>آدرس:</b> {address}\n"
        f"🆔 <b>شناسه تلگرام مشتری:</b> <code>{chat_id}</code>\n"
        "━━━━━━━━━━━━━━━\n"
        "📌 لطفاً فیش بالا را با مبلغ کل بررسی و تأیید فرمایید."
    )
    try:
        bot.send_photo(ADMIN_CHAT_ID, file_id, caption=admin_caption)
    except Exception as e:
        print(f"Error forwarding receipt to admin: {e}")

# ---------------------------------------------------------
# ۸. اجرای دائمی ربات
# ---------------------------------------------------------
if __name__ == "__main__":
    print("Kadoochi Bot is running with enhanced invoice & shipping support...")
    bot.infinity_polling(skip_pending=True)
