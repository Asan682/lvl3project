import telebot
from telebot import types
from logic import manager
from config import token
bot = telebot.TeleBot(token)
# Список курсов строго в нижнем регистре для проверки
AVAILABLE_GROUPS = ["пайтон", "пайтон про", "пайтон лвл 3", "юнити", "графический дизайн"]

# Главная клавиатура с кнопками курсов
def get_groups_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("Пайтон")
    btn2 = types.KeyboardButton("Пайтон Про")
    btn3 = types.KeyboardButton("Пайтон лвл 3")
    btn4 = types.KeyboardButton("Юнити")
    btn5 = types.KeyboardButton("Графический дизайн")
    markup.add(btn1, btn2, btn3, btn4, btn5)
    return markup

@bot.message_handler(commands=['start'])
def start_cmd(message):
    bot.send_message(
        message.chat.id, 
        "Привет! Выбери курс, чтобы узнать его расписание:", 
        reply_markup=get_groups_keyboard()
    )

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    chat_id = message.chat.id
    text = message.text
    text_lower = text.lower()

    # Если пользователь выбрал курс из списка
    if text_lower in AVAILABLE_GROUPS:
        # Ищем и маленькими буквами, и с большой на всякий случай
        schedule = manager.get_schedule(text_lower)
        if not schedule:
            schedule = manager.get_schedule(text.capitalize())
        
        # Если вообще ничего не нашли
        if not schedule:
            # Давай проверим, а что вообще есть в базе?
            all_school = manager.get_all_school_schedule()
            existing_groups = [row[1] for row in all_school] if all_school else []
            
            bot.send_message(
                chat_id, 
                f"В базе нет курса '{text_lower}'.\nТам сейчас записаны только: {existing_groups}"
            )
            return
            
        # Беру первый элемент из списка [0] и распаковываю его
        time_lesson, day_lesson = schedule[0]
        
        bot.send_message(
            chat_id, 
            f"📋 *Расписание курса {text}:*\n\n📅 *День:* {day_lesson}\n🕰 *Время:* {time_lesson}",
            parse_mode="Markdown"
        )
        return


    bot.send_message(chat_id, "Пожалуйста, используй кнопки на клавиатуре.")

if __name__ == "__main__":
    print("Бот успешно запущен и готов к тестам!")
    bot.infinity_polling()

