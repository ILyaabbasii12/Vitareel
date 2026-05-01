
import telebot, os
from dotenv import load_dotenv
from core_db import init, cur, conn

load_dotenv()
init()

bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))

def menu():
    kb = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("🛒 فروشگاه","💰 کیف پول")
    kb.add("📦 سرویس‌های من","🆘 پشتیبانی")
    return kb

@bot.message_handler(commands=['start'])
def start(m):
    cur.execute("INSERT OR IGNORE INTO users(id,name) VALUES(?,?)",
                (m.from_user.id, m.from_user.first_name))
    conn.commit()

    bot.send_message(m.chat.id,"✨ به ویرا نت خوش آمدید",reply_markup=menu())

bot.infinity_polling()
