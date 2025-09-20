import os
import telebot

# Telegram Bot Token (Railway এ Environment Variable এ সেট করবেন)
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "✅ বট চালু হয়েছে! কেমন আছেন? 😃")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, f"আপনি লিখেছেন: {message.text}")

print("🤖 Bot is running...")

bot.infinity_polling()
