import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# گرفتن توکن از متغیرهای محیطی رندر (یا جایگذاری مستقیم توکن ربات)
TOKEN = os.environ.get('TELEBOT_TOKEN', '
8652789729:AAFy-Xg5ylOw2cNq5bkuxv5CZePbCrGOZao')
bot = telebot.TeleBot(TOKEN)

# تابع ساخت منوی اصلی کلیدهای شیشه‌ای (Inline)
def main_menu():
    markup = InlineKeyboardMarkup()
    markup.row_width = 2
    markup.add(
        InlineKeyboardButton("🎁 دسته‌بندی هدایای کودک", callback_data="categories"),
        InlineKeyboardButton("👶 راهنمای انتخاب بر اساس سن", callback_data="age_guide"),
        InlineKeyboardButton("📞 ارتباط با پشتیبانی / ثبت سفارش", callback_data="support"),
        InlineKeyboardButton("ℹ️ درباره کادوچی", callback_data="about")
    )
    return markup

# هندلر دستور شروع (/start)
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        f"سلام {message.from_user.first_name} عزیز! 👋\n\n"
        "به ربات رسمی **کادوچی** (مرکز تخصصی هدایای فکری و اسباب‌بازی کودکان) خوش آمدید. 🎁\n\n"
        "ما اینجا به شما کمک می‌کنیم بهترین و مناسب‌ترین هدیه را برای رشد، یادگیری و سرگرمی کودک خود انتخاب کنید.\n\n"
        "لطفاً از منوی زیر یکی از گزینه‌ها را انتخاب کنید:"
    )
    bot.send_message(message.chat.id, welcome_text, parse_mode='Markdown', reply_markup=main_menu())

# مدیریت کلیک روی دکمه‌های شیشه‌ای
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "categories":
        text = "🎁 **دسته‌بندی هدایای کادوچی:**\n\n1️⃣ اسباب‌بازی‌های فکری و آموزشی\n2️⃣ عروسک و وسایل نقش‌آفرینی\n3️⃣ بازی‌های حرکتی و ورزشی\n4️⃣ کتاب و محصولات هنری"
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
        bot.edit_message_text(text=text, chat_id=call.message.chat.id, message_id=call.message.message_id, parse_mode='Markdown', reply_markup=markup)

    elif call.data == "age_guide":
        text = "👶 **راهنمای انتخاب هدیه بر اساس سن:**\n\n• نوزاد تا ۱ سال (حسی و حرکتی)\n• ۱ تا ۳ سال (نوپا و کشف محیط)\n• ۳ تا ۶ سال (بازی‌های فکری و تخیلی)\n• ۶ سال به بالا (استراتژیک و آموزشی)"
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
        bot.edit_message_text(text=text, chat_id=call.message.chat.id, message_id=call.message.message_id, parse_mode='Markdown', reply_markup=markup)

    elif call.data == "support":
        text = "📞 **ارتباط با پشتیبانی کادوچی:**\n\nبرای ثبت سفارش نهایی، مشاوره تخصصی یا پیگیری ارسال، می‌توانید با شماره‌های ما در ارتباط باشید یا به مدیر کانال پیام دهید:\n\n💬 @Kadoochi_Support"
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
        bot.edit_message_text(text=text, chat_id=call.message.chat.id, message_id=call.message.message_id, parse_mode='Markdown', reply_markup=markup)

    elif call.data == "about":
        text = "ℹ️ **درباره کادوچی:**\n\nکادوچی پلتفرم هوشمند معرفی و عرضه بهترین هدایای کودکان با تمرکز بر ارزش‌های آموزشی، مهارت‌آموزی و شادی کودکان شماست."
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
        bot.edit_message_text(text=text, chat_id=call.message.chat.id, message_id=call.message.message_id, parse_mode='Markdown', reply_markup=markup)

    elif call.data == "back_to_main":
        text = "به منوی اصلی کادوچی برگشتید. لطفاً گزینه مورد نظر را انتخاب کنید:"
        bot.edit_message_text(text=text, chat_id=call.message.chat.id, message_id=call.message.message_id, parse_mode='Markdown', reply_markup=main_menu())

# پاسخ به پیام‌های متنی عادی (جهت راهنمایی کاربر به استفاده از منو)
@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    bot.send_message(
        message.chat.id,
        "برای شروع یا دسترسی به بخش‌های مختلف، لطفاً از دستور /start استفاده کنید یا روی دکمه‌های زیر بزنید:",
        reply_markup=main_menu()
    )

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()
