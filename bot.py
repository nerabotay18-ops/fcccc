import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask
from threading import Thread
import os

# --- НАСТРОЙКИ ---
TOKEN = '9141243902:AAHMBylsAC6caZDlGzXX32uMYe01VXgCH5o' 
MY_TG = 'Tg_Trygame'

bot = telebot.TeleBot(TOKEN)
app = Flask('')

def get_main_keyboard():
    markup = InlineKeyboardMarkup()
    btn_services = InlineKeyboardButton("Мои услуги", callback_data="services")
    btn_profile = InlineKeyboardButton("Написать мне", url=f"https://t.me/{MY_TG}")
    markup.row(btn_services)
    markup.row(btn_profile)
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = (
        "<b>Привет! Это бот моих услуг.</b>\n\n"
        "Здесь ты можешь посмотреть, чем я занимаюсь, "
        "и сразу написать мне в личку.\n\n"
        "Жми на кнопки ниже 👇"
    )
    bot.send_message(message.chat.id, text, parse_mode='HTML', reply_markup=get_main_keyboard())

@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    if call.data == "services":
        bot.send_message(call.message.chat.id, "услуги: продажа 0.1 тона для красивого профиля! услуга осинт специалиста, найду все о человеке, .")
        bot.answer_callback_query(call.id)

@app.route('/')
def home():
    return "Бот работает 24/7!"

def run_web():
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run_web)
    t.start()

if __name__ == "__main__":
    keep_alive()
    bot.infinity_polling()
