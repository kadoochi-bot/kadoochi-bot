
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot

# وب‌سرور سبک برای راضی نگه داشتن رندر
class DummyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is alive!")

def run_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), DummyServer)
    server.serve_forever()

# اجرای سرور در پس‌زمینه
threading.Thread(target=run_server, daemon=True).start()

# اجرای ربات تلگرام
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN در Environment Variables تنظیم نشده است.")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message, "سلام! به ربات کادوچی خوش آمدید. برای دیدن هدیه‌های کودک، پیام بدهید.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

print("Bot is starting...")
bot.infinity_polling()
