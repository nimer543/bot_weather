


import telebot
import requests
import json
from config import BOT_TOKEN,API


bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(['start'])
def start(message):
    bot.send_message(message.chat.id,'Hello, which city are you interested in the weather forecast for?')

@bot.message_handler(content_types=['text'])
def weather(message):
    city = message.text.strip().lower()
    res = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric")
    data = json.loads(res.text)
    try:
        bot.send_message(message.chat.id,f"Current weather: {data["main"]["temp"]} degrees Celsius")
        if data["main"]["temp"] >= 17 and data["main"]["temp"] < 30:
                file = open('./img1.jpeg','rb')
                bot.send_photo(message.chat.id,file)
        elif data["main"]["temp"] >= 30:
                file = open('./img3.jpeg','rb')
                bot.send_photo(message.chat.id,file)
        elif data["main"]["temp"] < 17 and data["main"]["temp"] >= 5 :
                file = open('./img4.jpeg','rb')
                bot.send_photo(message.chat.id,file)
        elif data["main"]["temp"] < 5:
                file = open('./img2.jpeg','rb')
                bot.send_photo(message.chat.id,file)
    except KeyError:
          bot.send_message(message.chat.id,"Unfortunately, I don't have any information about this city :(")
    




bot.polling(non_stop=True)

