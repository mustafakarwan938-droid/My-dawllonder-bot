import telebot
from telebot import types
import yt_dlp
import os

# زانیارییەکانت
API_TOKEN = '8754838936:AAHvZ_cRl0UoF6cRNR5stEiJSTZDX0pqrO8'
ADMIN_ID = 7440628972  
CHANNEL_USERNAME = "liZz4rd_01" 
DEV_LINK = "https://t.me/Roben_01" 

bot = telebot.TeleBot(API_TOKEN)

# دروستکردنی فایلی خەزنکردنی ئایدی ئەندامەکان
if not os.path.exists("users.txt"):
    with open("users.txt", "w") as f: pass

def add_user(user_id):
    with open("users.txt", "r") as f:
        users = f.read().splitlines()
    if str(user_id) not in users:
        with open("users.txt", "a") as f:
            f.write(f"{user_id}\n")

# پشکنینی جۆینی چەناڵ
def is_subscribed(user_id):
    try:
        status = bot.get_chat_member(f"@{CHANNEL_USERNAME}", user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return True

# فەرمانی دەستپێک
@bot.message_handler(commands=['start'])
def start(message):
    add_user(message.chat.id)
    
    if not is_subscribed(message.chat.id):
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("➕ جۆینی چەناڵ بکە", url=f"https://t.me/{CHANNEL_USERNAME}"))
        bot.send_message(message.chat.id, f"<b>⚠️ بـەخـێـرهـاتـی بـەڕێـز {message.from_user.first_name}</b>\n\nبۆ ئەوەی بتوانیت بۆتەکە بەکاربهێنیت، تکایە جۆینی چەناڵی فەرمی بکە، پاشان بنووسەوە /start", reply_markup=markup, parse_mode="HTML")
        return

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("👨‍💻 گـەشـەپـێـدەری بۆت", "⚙️ پانێڵی بەڕێوەبردن")
    
    welcome_text = f"""
<b>• بـەخـێـرهـاتـی بـۆ بـۆتـی داگـرتـن 📥</b>
<b>• تەنها لینکی ڤیدیۆکە بنێرە و بۆت دای دەگرم ✨</b>
------------------------------------------
<b>• پـڕۆفـایـلـی تـۆ :</b> <a href='tg://user?id={message.chat.id}'>{message.from_user.first_name}</a>
    """
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup, parse_mode="HTML")

# پانێڵی ئەدمین
@bot.message_handler(func=lambda message: message.text == "⚙️ پانێڵی بەڕێوەبردن" and message.chat.id == ADMIN_ID)
def admin_panel(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📢 ناردنی نامە بۆ هەمووان", "👥 ئاماری ئەندامەکان")
    markup.add("🔙 گەڕانەوە")
    bot.send_message(message.chat.id, "<b>• بـەخـێـرهـاتـی بـۆ پـانـێـڵـی ئـەدمـیـن ⚙️</b>", reply_markup=markup, parse_mode="HTML")

@bot.message_handler(func=lambda message: message.text == "👥 ئاماری ئەندامەکان" and message.chat.id == ADMIN_ID)
def stats(message):
    with open("users.txt", "r") as f:
        count = len(f.readlines())
    bot.send_message(message.chat.id, f"<b>• ژمارەی ئەندامان : {count} کەس</b>", parse_mode="HTML")

@bot.message_handler(func=lambda message: message.text == "📢 ناردنی نامە بۆ هەمووان" and message.chat.id == ADMIN_ID)
def request_broadcast(message):
    sent = bot.send_message(message.chat.id, "<b>• پەیامەکە بنێرە تا بۆ هەمووانی بنێرم :</b>", parse_mode="HTML")
    bot.register_next_step_handler(sent, do_broadcast)

def do_broadcast(message):
    with open("users.txt", "r") as f:
        users = f.read().splitlines()
    success = 0
    for user in users:
        try:
            bot.copy_message(user, message.chat.id, message.message_id)
            success += 1
        except: pass
    bot.send_message(message.chat.id, f"<b>✅ پەیامەکە بۆ {success} کەس ناردرا .</b>", parse_mode="HTML")

@bot.message_handler(func=lambda message: message.text == "👨‍💻 گـەشـەپـێـدەری بۆت")
def developer(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("• پـەیـوەنـدی کـردن •", url=DEV_LINK))
    bot.send_message(message.chat.id, "<b>• بۆ پەیوەندی کردن بە گەشەپێدەر کلیک لێرە بکە :</b>", reply_markup=markup, parse_mode="HTML")

@bot.message_handler(func=lambda message: message.text == "🔙 گەڕانەوە")
def back(message):
    start(message)

# داگرتنی ڤیدیۆ
@bot.message_handler(func=lambda message: message.text.startswith("http"))
def download_video(message):
    if not is_subscribed(message.chat.id):
        return
    url = message.text
    msg = bot.reply_to(message, "<b>⏳ خەریکی داگرتنم...</b>", parse_mode="HTML")
    file_name = f"video_{message.chat.id}.mp4"
    ydl_opts = {'format': 'best', 'outtmpl': file_name, 'quiet': True}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        with open(file_name, 'rb') as video:
            bot.send_video(message.chat.id, video, caption="<b>✨ ڤـیـدیـۆکـەت ئـامـادەیە\n\nBy Mustafa 🛠</b>", parse_mode="HTML")
        os.remove(file_name)
        bot.delete_message(message.chat.id, msg.message_id)
    except:
        bot.edit_message_text("<b>❌ ببوورە، هەڵەیەک ڕوویدا لە داگرتن.</b>", message.chat.id, msg.message_id, parse_mode="HTML")
        if os.path.exists(file_name): os.remove(file_name)

bot.infinity_polling()
