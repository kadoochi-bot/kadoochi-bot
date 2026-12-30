import os
import telebot

TOKEN = os.getenv('BOT_TOKEN')
if not TOKEN:
    print("Error: BOT_TOKEN environment variable not set!")
    exit(1)

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
سلام ربات کادوچی فعال است! هدیه هدفمند کودک به زودی..."):
    bot.reply_to(message, "سلام! ربات کادوچی فعال است. به زودی خدمات هدیه هدفمند کودک در اینجا ارائه می‌شود.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "پیام شما دریافت شد. در حال توسعه امکانات کادوچی هستیم...")

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()
