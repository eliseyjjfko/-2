
import telebot
from main import gen_pass
import os, random
    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("8313287396:AAGKcSFg3gTwPJogoFTPeWqrEISZIxJbIdI")
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь! /hello,/bye,/mem,/password,/ideas")
    
@bot.message_handler(commands=['hello'])
def send_hello(message):
        bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['password'])
def send_password(message):
       password = gen_pass(10)
       bot.reply_to(message, f"Вот твой сгенерированный пароль: {password}")
        
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['mem'])
def send_mem(message):
    random_mem = random.choice(os.listdir("images"))
    with open(f'images/{random_mem}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)    


@bot.message_handler(commands=['ideas'])
def send_ideas(message):
    new_ideas = ["Дозатор для круп и сахара","Органайзер для губок и щёток","Подставка для зонтов","Горшки и кашпо для цветов","Декоративные фигурки","Выкинуть в специальный мусорный бак"]
    bot.reply_to(message,f"Что можно сделать с пластиком {random.choice(new_ideas)}")
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
    
bot.polling()