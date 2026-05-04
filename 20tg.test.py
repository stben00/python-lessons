import telebot
from telebot import types

TOKEN = "8786953865:AAHtEpzHQ7qR_8JfrQeOkXuGmGxuYfO07N0"

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=2)

    btn_yes = types.InlineKeyboardButton("Да", callback_data="yes")
    btn_no = types.InlineKeyboardButton("Нет", callback_data="no")

    markup.add(btn_yes, btn_no)

    bot.send_message(
        message.chat.id,
        "Выбери:",
        reply_markup=markup
    )


@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "yes":
        bot.send_message(call.message.chat.id, "Отлично")

    elif call.data == "no":
        bot.send_message(call.message.chat.id, "Жаль")

    bot.answer_callback_query(call.id)



@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "menu1":
        markup = types.InlineKeyboardMarkup()
        back = types.InlineKeyboardMarkup("Назад",  callback_data="back")
        markup.add(back)

        bot.edit_message_text("Ты в меню 1  ", call.message.chat.id, call.message.message_id,reply_markup=markup)


    elif call.data == 'back':
        markup = types.InlineKeyboardMarkup(row_width=2)
        bth1 = types.InlineKeyboardMarkup("Меню 1", callback_data = "menu1")
        bth2 = types.InlineKeyboardMarkup("Меню2", callback_data = "menu2")
        markup.add(bth1,bth2)
        bot.edit_message_text("Главное Меню : ", call.message.chat.id, call.message.message_id,reply_markup=markup)

@bot.message_handler(content_types=["text"])
def type_mess(message):
    text = message.text.lower()

    if text == "info":
        bot.send_message(message.chat.id, "Это информационный раздел.")

    elif text == "send message":
        bot.send_message(message.chat.id, "Напиши сообщение.")

    elif "hi" in text or "good morning" in text:
        bot.send_message(message.chat.id, "Привет, как дела?")

    else:
        bot.send_message(message.chat.id, "Я тебя не понял.")


if __name__ == "__main__":
    bot.polling(non_stop=True)