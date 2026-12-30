import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("BOT_TOKEN is not set")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start", "help"])
def send_welcome(message):
    bot.reply_to(message, "سلام! ربات کادوچی فعاله. به‌زودی هدیه‌های هدفمند کودک رو معرفی می‌کنیم.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "پیامت دریافت شد؛ امکانات کادوچی در حال توسعه است.")

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
