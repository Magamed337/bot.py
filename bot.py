import random
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Включим логирование
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен вашего бота (замените на свой)
TOKEN = "8408686411:AAHLX0O6ArWmJxVYOLJHvX6uYhEoDLmkR8c"

# Клавиатура для удобства
keyboard = [["🔢 Погадать на цифре", "🎲 Случайное число"],
            ["📊 Анализ числа", "🌟 Особые числа"]]

# Список предсказаний для разных цифр
predictions = {
    0: "Ноль символизирует бесконечность и новые начинания. Это время завершения одного цикла и начала другого.",
    1: "Единица - число лидерства и новых начинаний. Сейчас время действовать самостоятельно!",
    2: "Двойка означает гармонию и партнерство. Обратите внимание на отношения с близкими.",
    3: "Тройка - число творчества и общения. Ваши идеи сейчас особенно ценны!",
    4: "Четверка символизирует стабильность и труд. Уделите внимание основам и планированию.",
    5: "Пятерка - число изменений и приключений. Готовьтесь к неожиданным событиям!",
    6: "Шестерка связана с домом и семьей. Проявите заботу о близких.",
    7: "Семерка - мистическое число удачи и мудрости. Доверяйте своей интуиции!",
    8: "Восьмерка символизирует изобилие и успех. Финансовые возможности на подходе.",
    9: "Девятка означает завершение и мудрость. Подводите итоги и готовьтесь к новому."
}

# Специальные числа
special_numbers = {
    11: "Мастер-число! Символизирует духовное просветление и интуицию.",
    22: "Мастер-строитель! Число великих свершений и практической реализации идей.",
    33: "Мастер-учитель! Число служения человечеству и высшего сострадания.",
    777: "Ангельское число! Сильный знак удачи и божественного руководства."
}

# Обработчик команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = """🔮 *Добро пожаловать в Гадалку цифр!*

Я помогу вам:
• Погадать на конкретной цифре (0-9)
• Получить случайное число с предсказанием
• Узнать значение особых чисел
• Проанализировать ваше число

Выберите действие на клавиатуре или просто отправьте мне цифру!"""
    
    await update.message.reply_text(
        welcome_text,
        parse_mode='Markdown',
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

# Обработчик команды /help
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = """📖 *Как пользоваться ботом:*

1. *Отправьте цифру от 0 до 9* - получите предсказание
2. *Используйте кнопки:*
   • 🔢 Погадать на цифре - введите конкретное число
   • 🎲 Случайное число - получите случайное число с предсказанием
   • 📊 Анализ числа - подробный анализ вашего числа
   • 🌟 Особые числа - информация о мастер-числах

3. *Можно анализировать:* 
   • Однозначные числа (0-9)
   • Двузначные числа
   • Особые числа (11, 22, 33, 777)

*Примеры команд:*
`/start` - начать сначала
`/number 7` - гадание на цифре 7
`/random` - случайное число"""
    
    await update.message.reply_text(help_text, parse_mode='Markdown')

# Функция для отправки предсказания
async def send_prediction(update: Update, number: int, source: str = ""):
    if 0 <= number <= 9:
        prediction = predictions[number]
        emojis = ["0️⃣", "1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣"]
        
        if source:
            message = f"🎲 *Ваше {source} число:* {emojis[number]}\n\n"
        else:
            message = f"🔮 *Цифра {emojis[number]}*\n\n"
        
        message += f"*Значение:* {prediction}\n\n"
        
        # Добавляем дополнительные советы
        advice = get_advice(number)
        message += f"*Совет на сегодня:*\n{advice}"
        
        await update.message.reply_text(message, parse_mode='Markdown')
    else:
        await update.message.reply_text("Пожалуйста, введите цифру от 0 до 9")

# Функция для получения совета
def get_advice(number: int) -> str:
    advice_list = [
        "Расслабьтесь и позвольте событиям идти своим чередом.",
        "Будьте смелее в своих решениях!",
        "Ищите компромиссы в общении с другими.",
        "Проявите творческий подход к решению задач.",
        "Сосредоточьтесь на практических вопросах.",
        "Будьте открыты новым возможностям.",
        "Уделите время семье и близким.",
        "Доверяйте своей интуиции сегодня.",
        "Смело беритесь за финансовые вопросы.",
        "Подведите итоги и наметьте новые цели."
    ]
    return advice_list[number] if 0 <= number <= 9 else "Следуйте зову сердца."

# Функция анализа числа
async def analyze_number(update: Update, number: int):
    if number < 0:
        await update.message.reply_text("Пожалуйста, введите положительное число!")
        return
    
    if 0 <= number <= 9:
        await send_prediction(update, number)
    
    elif number in special_numbers:
        emoji = "✨"
        if number == 11: emoji = "🌙"
        elif number == 22: emoji = "🏗️"
        elif number == 33: emoji = "👁️"
        elif number == 777: emoji = "😇"
        
        message = f"{emoji} *Мастер-число {number}*\n\n"
        message += f"*Значение:* {special_numbers[number]}\n\n"
        message += "*Энергия этого числа очень мощная!*\n"
        message += "Обращайте внимание, когда видите это число вокруг себя."
        
        await update.message.reply_text(message, parse_mode='Markdown')
    
    elif 10 <= number <= 99:
        # Анализ двузначного числа
        tens = number // 10
        ones = number % 10
        
        message = f"🔢 *Анализ числа {number}*\n\n"
        message += f"Состоит из цифр: *{tens}* и *{ones}*\n\n"
        
        if tens in predictions:
            message += f"*Десятки ({tens}):* {predictions[tens]}\n\n"
        if ones in predictions:
            message += f"*Единицы ({ones}):* {predictions[ones]}\n\n"
        
        # Сумма цифр
        digit_sum = tens + ones
        if digit_sum > 9:
            digit_sum = digit_sum // 10 + digit_sum % 10
        
        message += f"*Сумма цифр:* {digit_sum}\n"
        if digit_sum in predictions:
            message += f"*Итоговое влияние:* {predictions[digit_sum]}"
        
        await update.message.reply_text(message, parse_mode='Markdown')
    
    elif 100 <= number <= 999:
        # Анализ трехзначного числа
        hundreds = number // 100
        tens = (number // 10) % 10
        ones = number % 10
        
        message = f"🔢 *Анализ числа {number}*\n\n"
        message += f"Состоит из цифр: *{hundreds}*, *{tens}* и *{ones}*\n\n"
        
        if hundreds in predictions:
            message += f"*Сотни ({hundreds}):* {predictions[hundreds]}\n\n"
        if tens in predictions:
            message += f"*Десятки ({tens}):* {predictions[tens]}\n\n"
        if ones in predictions:
            message += f"*Единицы ({ones}):* {predictions[ones]}\n\n"
        
        # Сумма цифр
        digit_sum = hundreds + tens + ones
        message += f"*Сумма цифр:* {digit_sum}\n"
        if digit_sum in predictions:
            message += f"*Итоговое влияние:* {predictions[digit_sum]}"
        elif digit_sum > 9:
            # Если сумма больше 9, складываем еще раз
            final_sum = digit_sum // 10 + digit_sum % 10
            if final_sum in predictions:
                message += f"*Итоговое влияние (после сокращения):* {predictions[final_sum]}"
        
        await update.message.reply_text(message, parse_mode='Markdown')
    
    else:
        await update.message.reply_text(
            "Число должно быть от 0 до 999.\n"
            "Попробуйте еще раз!",
            parse_mode='Markdown'
        )

# Обработчик текстовых сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    
    if text == "🔢 Погадать на цифре":
        await update.message.reply_text("Введите цифру от 0 до 9:")
        return
    
    elif text == "🎲 Случайное число":
        number = random.randint(0, 9)
        await send_prediction(update, number, "случайное")
        return
    
    elif text == "📊 Анализ числа":
        await update.message.reply_text("Введите число для подробного анализа (от 0 до 999):")
        return
    
    elif text == "🌟 Особые числа":
        special_info = "🌟 *Особые числа:*\n\n"
        for num, desc in special_numbers.items():
            special_info += f"*{num}*: {desc}\n\n"
        special_info += "Эти числа считаются особенно сильными и несут особые вибрации."
        await update.message.reply_text(special_info, parse_mode='Markdown')
        return
    
    # Пытаемся распознать число
    try:
        # Убираем все нецифровые символы
        clean_text = ''.join(filter(str.isdigit, text))
        if clean_text:
            number = int(clean_text)
            await analyze_number(update, number)
        else:
            await update.message.reply_text("Пожалуйста, введите число!")
    except ValueError as e:
        logger.error(f"Error processing message: {e}")
        await update.message.reply_text("Пожалуйста, введите корректное число!")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        await update.message.reply_text("Произошла ошибка. Попробуйте еще раз.")

# Обработчик команды /number
async def number_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        if context.args:
            number = int(context.args[0])
            if 0 <= number <= 9:
                await send_prediction(update, number, "выбранное")
            else:
                await update.message.reply_text("Пожалуйста, укажите цифру от 0 до 9!")
        else:
            await update.message.reply_text("Использование: /number <цифра от 0 до 9>")
    except ValueError:
        await update.message.reply_text("Пожалуйста, укажите корректную цифру!")

# Обработчик команды /random
async def random_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = random.randint(0, 9)
    await send_prediction(update, number, "случайное")

# Основная функция
def main():
    # Создаем приложение
    application = Application.builder().token(TOKEN).build()
    
    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("number", number_command))
    application.add_handler(CommandHandler("random", random_command))
    
    # Регистрируем обработчик текстовых сообщений
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запускаем бота
    logger.info("Бот запущен...")
    print("Бот запущен...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()