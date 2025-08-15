
# import telebot
# from config import TOKEN
# import webbrowser
# from telebot import types

# bot = telebot.TeleBot('7424069693:AAHl3AhARZl8EEfB8OKRxxUxm1Fv2LX-ZH4')

# @bot.message_handler(['start'])
# def start(message):
#     markup = types.ReplyKeyboardMarkup()
#     btn1 = types.KeyboardButton('Перейти на сайт')
#     markup.row(btn1)
#     btn2 = types.KeyboardButton('Удалить фото')
#     btn3 = types.KeyboardButton('Редактировать')   
#     markup.row(btn2,btn3) 
#     bot.send_message(message.chat.id,f'Привет {message.from_user.first_name}',reply_markup=markup)
#     file = open('./photo.jpg','rb')
#     bot.send_photo(message.chat.id,file,reply_markup=markup)
# # @bot.message_handler(commands=['start'])
# # def main(messege):
# #     bot.send_message(messege.chat.id,f'Привет {messege.from_user.first_name} , я украл твои данные)')
# #     if (messege.from_user.language_code) == 'ru':
# #        bot.send_message(messege.chat.id,'Я знаю что ты говоришь по русски)))')
# #     else:
# #         bot.send_message(messege.chat.id,'I know you do not speak russian')

# @bot.message_handler(commands=['site'])
# def site(message):
#     webbrowser.open('https://www.youtube.com/watch?v=-l_CYgBj4IE&list=PL0lO_mIqDDFUev1gp9yEwmwcy8SicqKbt&index=3')

# @bot.message_handler(content_types=['photo'])
# def photo(message):
#     print("Получен callback-запрос!") # <-- Добавьте это
#     markup = types.InlineKeyboardMarkup()
#     btn3 = (types.InlineKeyboardButton('Перейти на сайт',url='https://youtube.com/shorts/UAAFuzXic2w?si=Y9TVtyhUieQQVWif'))
#     markup.row(btn3)
#     btn1 = types.InlineKeyboardButton('Удалить',callback_data='delete')
#     btn2 = types.InlineKeyboardButton('Реадктировать',callback_data='edit')
#     markup.row(btn1,btn2)
#     bot.reply_to(message,'Какая красота',reply_markup=markup)




# @bot.callback_query_handler(func = lambda call: True)
# def callback_message(callback):
#     if callback.data == 'delete':
#         bot.delete_message(callback.message.chat.id,callback.message.message_id - 1)
#     elif callback.data == 'edit':
#         bot.edit_message_text('Edit text',callback.message.chat.id,callback.message.message_id)

    
# bot.polling(non_stop=True)

#----------

# import telebot
# from telebot import types
# import requests
# import threading
# import time
# import json

# BOT_TOKEN = '7424069693:AAHl3AhARZl8EEfB8OKRxxUxm1Fv2LX-ZH4'
# RIA_API_KEY = 'YOUR_RIA_API_KEY'

# bot = telebot.TeleBot(BOT_TOKEN)

# user_filters = {}
# user_last_seen = {}
# states = {}

# BASE_URL = 'https://developers.ria.com/auto/search'
# HEADERS = {'Content-Type': 'application/json'}


# def save_data():
#     with open('filters.json', 'w') as f:
#         json.dump({'filters': user_filters, 'seen': user_last_seen}, f)


# def load_data():
#     global user_filters, user_last_seen
#     try:
#         with open('filters.json', 'r') as f:
#             data = json.load(f)
#             user_filters = data.get('filters', {})
#             user_last_seen = {int(k): set(v) for k, v in data.get('seen', {}).items()}
#     except FileNotFoundError:
#         pass


# def search_auto_ria(filters):
#     params = {
#         'api_key': RIA_API_KEY,
#         'marka_id': filters['marka_id'],
#         'model_id': filters['model_id'],
#         'year': filters['year'],
#         'engineVolume': filters['engine'],
#         'countpage': 10
#     }
#     resp = requests.get(BASE_URL, params=params)
#     resp.raise_for_status()
#     return resp.json().get('result', {}).get('searchResult', [])


# @bot.message_handler(commands=['start'])
# def cmd_start(m):
#     bot.send_message(m.chat.id, "Привет! Введи marka_id (число):")
#     states[m.chat.id] = 'marka_id'


# @bot.message_handler(func=lambda msg: states.get(msg.chat.id) == 'marka_id')
# def get_marka(msg):
#     user_filters[msg.chat.id] = {'marka_id': msg.text}
#     bot.send_message(msg.chat.id, "model_id:")
#     states[msg.chat.id] = 'model_id'


# @bot.message_handler(func=lambda msg: states.get(msg.chat.id) == 'model_id')
# def get_model(msg):
#     states[msg.chat.id] = 'year'


# @bot.message_handler(func=lambda msg: states.get(msg.chat.id) == 'year')
# def get_year(msg):
#     user_filters[msg.chat.id]['year'] = msg.text
#     bot.send_message(msg.chat.id, "engineVolume:")
#     states[msg.chat.id] = 'engine'


# @bot.message_handler(func=lambda msg: states.get(msg.chat.id) == 'engine')
# def get_engine(msg):
#     user_filters[msg.chat.id]['engine'] = msg.text
#     states[msg.chat.id] = None
#     user_last_seen[msg.chat.id] = set()
#     bot.send_message(msg.chat.id, "Фильтр сохранён! Объявления будут приходить автоматически.")
#     save_data()


# def auto_check():
#     while True:
#         for user_id, filters in user_filters.items():
#             try:
#                 ads = search_auto_ria(filters)
#                 seen = user_last_seen.setdefault(int(user_id), set())
#                 fresh = [a for a in ads if a['autoData']['id'] not in seen]

#                 for a in fresh[:3]:
#                     title = a['autoData']['title']
#                     price = a['autoData']['USD']
#                     link = a['linkToView']
#                     bot.send_message(user_id, f"{title}\n{price} $\n{link}")
#                     seen.add(a['autoData']['id'])

#                 if fresh:
#                     save_data()
#             except Exception as e:
#                 print(f"Ошибка для {user_id}: {e}")

#         time.sleep(300)  # каждые 5 минут


# load_data()
# th = threading.Thread(target=auto_check)
# th.daemon = True
# th.start()

# bot.polling(non_stop=True)

#----------

# import telebot
# import sqlite3
# from telebot import types



# BOT_TOKEN = '7424069693:AAHl3AhARZl8EEfB8OKRxxUxm1Fv2LX-ZH4'

# bot = telebot.TeleBot(BOT_TOKEN)
# name = None

# @bot.message_handler(['start'])
# def check_db(message):
#     conn =sqlite3.connect('test_db.sql')
#     cur = conn.cursor()
#     cur.execute("CREATE TABLE IF NOT EXISTS users(id int auto_increment primary key,name varchar(50),pass varchar(50))")
#     conn.commit()
#     cur.close()
#     conn.close()
#     bot.send_message(message.chat.id, 'Пройдем регистрацию вместе!) Введи свое имя')
#     bot.register_next_step_handler(message,user_name)

# def user_name(message):
#     global name
#     name = message.text.strip()
#     bot.send_message(message.chat.id, 'Введи свой пароль')
#     bot.register_next_step_handler(message,user_pass)
    
# def user_pass(message):
#     password = message.text.strip()

#     conn =sqlite3.connect('test_db.sql')
#     cur = conn.cursor()
#     cur.execute("INSERT INTO users (name,pass) VALUES ('%s','%s')" % (name,password))
#     conn.commit()
#     cur.close()
#     conn.close()

#     markup = types.InlineKeyboardMarkup()
#     btn1 = types.InlineKeyboardButton('Список пользователей',callback_data='users')
#     markup.row(btn1)
#     bot.send_message(message.chat.id, 'Пользователь зарегестрирован',reply_markup=markup)

# @bot.callback_query_handler(func= lambda call: True)
# def callback(call):
#     conn =sqlite3.connect('test_db.sql')
#     cur = conn.cursor()

#     cur.execute("SELECT * FROM users")
#     users = cur.fetchall()

#     info =''
#     for el in users:
#         info += f'Имя: {el[1]}, Пароль: {el[2]}\n'

#     cur.close()
#     conn.close()

#     bot.send_message(call.message.chat.id,info)

    
# bot.polling(non_stop=True)

#----------

import telebot
import requests
import json

BOT_TOKEN = '7424069693:AAHl3AhARZl8EEfB8OKRxxUxm1Fv2LX-ZH4'
bot = telebot.TeleBot(BOT_TOKEN)
API = 'cfb0e4c95968d601d88f2f0b3847a4b3'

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

