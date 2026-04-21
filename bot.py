import logging
import asyncio
import os
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters.command import Command

load_dotenv()

# 1. Инициализация объектов
TOKEN = os.getenv("TOKEN")
bot = Bot(token=TOKEN.strip())
dp = Dispatcher()
logging.basicConfig(
    level=logging.INFO,
    filename="bot_log.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8" 
)



# 3. Обработка команды start
@dp.message(Command("start")) 
async def start_message(message: Message):
    user_name = message.from_user.full_name
    user_id = message.from_user.id
    text = (
        f"Салют, {user_name}!\n\n"
        "🤖 Я бот-переводчик. Помогаю переводить ФИО с кириллицы на латиницу "
        "по стандартам МИД.\n\n"
        "✏️ Ожидаю к приему ФИО на кириллице.\n"
        "Просто пришли мне текст, и я выдам результат!"
    )
    
    
    logging.info(f"{user_name} (ID: {user_id}) запустил бота")
    await bot.send_message(chat_id=user_id, text=text)

# 4. Обработка всех сообщений

# Список кириллических знаков (33 буквы)
s1= [
    'а', 'б', 'в', 'г', 'д', 'е', 'ё', 'ж', 'з', 'и', 'й', 'к', 'л', 'м', 'н', 
    'о', 'п', 'р', 'с', 'т', 'у', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 'ъ', 'ы', 'ь', 
    'э', 'ю', 'я'
]

# Список соответствующих латинских знаков по приказу МИД 2020 года
s2 = [
    'a', 'b', 'v', 'g', 'd', 'e', 'e', 'zh', 'z', 'i', 'i', 'k', 'l', 'm', 'n', 
    'o', 'p', 'r', 's', 't', 'u', 'f', 'kh', 'ts', 'ch', 'sh', 'shch', 'ie', 'y', '', 
    'e', 'iu', 'ia'
]


def translite(text):
  result = ""
  for i in text.lower():
    if i in s1:
      result += s2[s1.index(i)]
    elif i == " ":
      result += i
    else:
      return "Введите ФИО на кириллице!"
  return result.upper()



@dp.message()
async def echo_message(message: Message):
    original_text = message.text
    translated = translite(original_text)
    await message.answer(text=translated)

# 5. Запуск процесса пуллинга
async def main(): 
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main()) 
    except KeyboardInterrupt:
        print("Бот выключен")
