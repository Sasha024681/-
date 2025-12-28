import telebot
import random

bot = telebot.TeleBot("8206147513:AAFlydW7YRbh00YP34GV3yjM5TuKzSG3eJY")

images = ["5102edc74227500d8cc5e893f6cd5d5e.jpg", "images (1).jpeg", "images (2).jpeg", "images (3).jpeg", "images.jpeg", "what-do-you-think-is-the-worst-jumpscare-from-each-fnaf-game-v0-w74wi8r2ppnb1.webp", "Без названия.jpeg"]

@bot.message_handler(commands=['start'])
def handler_buttons(message):
    img_url = random.choice(images)
    img_1 = open(img_url,"rb")
    bot.send_photo(message.chat.id, img_1)

bot.polling()