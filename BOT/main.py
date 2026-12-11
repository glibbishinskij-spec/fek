from config import TOKEN
import telebot

bot = telebot.TeleBot(TOKEN)




    
@bot.message_handler(commands=["start"])
def start(message):
    name = message.from_user.first_name
    bot.send_message(message.chat.id, f"привет, {name}!")

@bot.message_handler(commands=["help"])
def help_cmd(message):
    bot.send_message(message.chat.id,"Команди: /start, /help,")
    
@bot.message_handler(content_types=["sticker"])
def on_sticker(message):
    file_id=message.sticker.file_id
    print(file_id)
    bot.send_message(message.chat.id,"Крутой стикире, но у меня есть и по круче, забери его обратно:")
    bot.send_sticker(message.chat.id, file_id)
    
@bot.message_handler()
def answer(message):
    bot.send_message(message.chat.id,"пр я помошник Глеба")

bot.polling(non_stop=True)
