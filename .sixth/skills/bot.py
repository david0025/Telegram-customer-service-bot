import telebot
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "🤖 Customer Service Bot: Hello! How can I help you today?")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    text = message.text.lower()
    if "price" in text:
        reply = "Our prices depend on the service. Can you specify what you need?"
    elif "hello" in text or "hi" in text:
        reply = "Hello! How can I assist you today?"
    elif "order" in text:
        reply = "You can place an order on our website or I can guide you."
    elif "refund" in text:
        reply = "Refunds take 3–5 business days after approval."
    elif "help" in text:
        reply = "Sure! Ask me about orders, prices, or refunds."
    elif "bye" in text:
        reply = "Goodbye! Have a great day 👋"
    else:
        reply = "Sorry, I didn't understand that. Try asking about orders, prices, or refunds."
    bot.reply_to(message, reply)

if __name__ == '__main__':
    bot.polling()
