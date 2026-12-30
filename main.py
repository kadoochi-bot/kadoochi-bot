import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN در Environment Variables تنظیم نشده است.")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message, "سلام! به ربات کادوچی خوش آمدید. برای دیدن هدیه‌های کودک، پیام بدهید.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "پیامتان دریافت شد؛ امکانات کادوچی در حال توسعه است.")

if __name__ == "__main__":
    bot.infinity_polling()
