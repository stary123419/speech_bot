from telegram import Update
from dotenv import load_dotenv
from voice import text_to_voice
import os
from telegram.ext import (ApplicationBuilder,
                        CommandHandler,
                        MessageHandler,
                        filters,
                        ContextTypes
)
# Загрузка переменных из .env
load_dotenv()
# Функция обрабатывает команду /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text=f"""Привет {update.effective_user.first_name}.
Я умею переводить текст в аудио, просто напиши мне текст, который хочешь превратить в звук.""")

# Переводит введеный текст в аудио
async def send_audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    voice_path = text_to_voice(update.message.text)
    await context.bot.send_voice(chat_id=update.effective_chat.id, voice=open(voice_path, 'rb'))

# Создание объекта app c токеном телеграм
app = ApplicationBuilder().token(os.getenv('TOKEN')).build()
# Хэндлер для команты старт
start_handler = CommandHandler('start', start)
app.add_handler(start_handler)
# Хэндлер для отправки преобразованного аудио
send_audio_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), send_audio)
app.add_handler(send_audio_handler)

# Запускает бот пока не будет остановлен с помощью Ctrl+C
app.run_polling()