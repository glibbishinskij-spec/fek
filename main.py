from config import TOKEN
import telebot

bot = telebot.TeleBot(TOKEN)




    
@bot.message_handler(commands=["start"])
def start(message):
    name = message.from_user.first_name
    bot.send_message(message.chat.id, f"Дарова, {name}!")

@bot.message_handler(commands=["help"])
def help_cmd(message):
    bot.send_message(message.chat.id,"Команди: /start, /help,")
    
@bot.message_handler(content_types=["sticker"])
def on_sticker(message):
    file_id=message.sticker.file_id
    print(file_id)
    bot.send_message(message.chat.id,"Крутой сткире, но у меня есть и по круче, забери его обратно:")
    bot.send_sticker(message.chat.id, file_id)
    
@bot.message_handler()
def answer(message):
    bot.send_message(message.chat.id,"А... а вы знали што.. што гта 6 вийдет на консолис нового поколеня")

bot.polling(non_stop=True)

