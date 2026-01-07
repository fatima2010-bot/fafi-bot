import telebot
import random
from apscheduler.schedulers.background import BackgroundScheduler

# Botun tənzimləmələri
bot = telebot.TeleBot("8564621336:AAGZUnmudmuvG_9Zk_B7Hj1VSvKR44wAN54")
GROUP_ID = -1003441237385
MY_OWN_ID = 2050925884

# Zikr siyahısı
zikrler = [
    "Subhənəllah (Allah pak və müqəddəsdir!) ✨",
    "Əlhəmdililləh (Allaha həmd olsun!) 🌸",
    "Allahu Əkbər (Allah ən böyükdür!) ☝️",
    "Lə iləhə illəllah (Allahdan başqa ibadətə layiq olan haqq ilah yoxdur!) ✨",
    "Əstəğfirullah (Allahdan bağışlanma diləyirəm) 🌸"
]

# Yenilənmiş Motivasiya siyahısı
motivasiyalar = [
    "Bu gün də özün üçün bir addım atdın — kiçik görünə bilər, amma səni böyük dəyişikliklərə aparır. 💛",
    "Bu gün özünə verdiyin sözə sadiq qaldınsa, artıq qalib sayılırsan. ✨",
    "Sən başladınsa, yarısını keçmisən deməkdir — indi sadəcə davam et və özünlə qürur duy. 💪",
    "Gec də olsa, günəş yenə doğur – sən də geciksən belə, parlayacaqsan.💫",
    "Əgər yorulmusansa, dayan – amma heç vaxt geri qayıtma.🎀"
]

def send_reminder():
    message_text = "السلام عليكم و رحمة الله و بركاته\n\nSabah in şəə Allah, Fiqh dərsi var, unutmayınn🌸"
    try:
        bot.send_message(GROUP_ID, message_text)
    except Exception as e:
        print(f"Xəta: {e}")

# Zamanlayıcı
scheduler = BackgroundScheduler()
scheduler.add_job(send_reminder, 'cron', day_of_week='tue', hour=18, minute=0)
scheduler.start()

# Qrupa yeni adam gələndə qarşılama mesajı
@bot.message_handler(content_types=['new_chat_members'])
def welcome_new_member(message):
    for user in message.new_chat_members:
        bot.send_message(message.chat.id, "Xoş gəldiniz 🌸")

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    msg_text = message.text.lower() if message.text else ""

    # 1. Avtomatik cavablar
    salam_variantlari = ["salam", "əssələmu aleykum", "esselemu aleykum"]
    if any(s in msg_text for s in salam_variantlari):
        bot.reply_to(message, "Va aleykum salam va rahmətullahi va bərəkətuhu! 🌸")
        return
    elif "yorulmuşam" in msg_text or "yorulmusam" in msg_text:
        bot.reply_to(message, "Sözsüz ki, hər çətinliyin ardınca asanlıq gəlir.(94:5)💗")
        return
    elif "necəsən" in msg_text or "necesen" in msg_text:
        bot.reply_to(message, "Əlhəmdulilləh, siz necəsiniz? 😊")
        return
    elif "neynirsən" in msg_text or "neynirsiniz" in msg_text:
        bot.reply_to(message, "Çox sağ olsun, siz neynirsiniz? 😊")
        return
    elif "haradasan" in msg_text or "hardasan" in msg_text:
        bot.reply_to(message, "Mən rəqəmsal dünyada, buludların üstündə - Fatimənin yanındayam! ☁️✨")
        return
    elif "adın nədir" in msg_text or "adin nedir" in msg_text or "adin ne" in msg_text:
        bot.reply_to(message, "Adım Fafi-dir, adımı Fatimə qoyub🤍")
        return

    # 2. Zikr funksiyası
    elif msg_text == "zikr":
        bot.reply_to(message, random.choice(zikrler))
        return

    # 3. Motivasiya funksiyası (Yenilənmiş siyahı ilə)
    elif "motivasiya" in msg_text or "motivasiyalı söz" in msg_text:
        bot.reply_to(message, random.choice(motivasiyalar))
        return

    # 4. Sizin Reply (Cavab) funksiyanız
    if message.chat.id == MY_OWN_ID and message.reply_to_message:
        try:
            if message.reply_to_message.forward_from:
                target_id = message.reply_to_message.forward_from.id
                bot.send_message(target_id, message.text)
                bot.send_message(MY_OWN_ID, "✅ Cavabınız çatdırıldı.")
        except Exception as e:
            bot.send_message(MY_OWN_ID, f"❌ Xəta: {e}")
        return

    # 5. Mesajları yönləndirmə
    if message.chat.type == 'private' and message.chat.id != MY_OWN_ID:
        bot.forward_message(MY_OWN_ID, message.chat.id, message.message_id)
        bot.send_message(MY_OWN_ID, "☝️ Bu mesajı 'Reply' edərək cavab verə bilərsiniz.")

print("Fafi yenilənmiş motivasiya sözləri ilə aktivdir!")
bot.infinity_polling()
import telebot
import requests

# Botun və Hava proqnozu API-nin sazlanması
TOKEN = "YOUR_BOT_TOKEN_HERE" # Öz tokenini bura yaz
WEATHER_API_KEY = "80d12e6d5427d1421e494a7e37672a0c"
bot = telebot.TeleBot(TOKEN)

# Hava Proqnozu Funksiyası
def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=az"
    try:
        response = requests.get(url).json()
        if response.get("main"):
            temp = response["main"]["temp"]
            desc = response["weather"][0].get("description", "məlumat yoxdur")
            # Temperaturu tam ədədə çeviririk ki, daha qəşəng görünsün
            return f"🌤 {city.capitalize()}: {int(temp)}°C, {desc}."
        return "Bağışla, bu şəhəri tapa bilmədim. 😔"
    except:
        return "Xəta baş verdi, interneti yoxla. 🛠"

# Yalnız Hava Mesajlarını İdarə Etmək
@bot.message_handler(func=lambda message: True)
def handle_weather(message):
    msg = message.text.lower().strip()

    # Əgər birbaşa şəhər adı yazılsa (Məs: Bakı, Gəncə, London)
    result = get_weather(msg)
    bot.send_message(message.chat.id, result)

# Botu işə salırıq
if name == "main":
    print("Fafi yalnız hava proqnozu üçün aktivdir...")
    bot.polling(none_stop=True)