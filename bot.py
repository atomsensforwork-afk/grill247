# bot.py
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from difflib import get_close_matches
from prices import prices  # наш прайс

API_TOKEN = '7959304564:AAH4TvHG7sZz6VobLKH45LegDn0ohOWpiG4'  # вставь сюда токен бота

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Функция исправления ошибок в названии
def correct_item(user_item):
    user_item = user_item.lower()
    matches = get_close_matches(user_item, prices.keys(), n=1, cutoff=0.6)
    if matches:
        return matches[0]
    return None

# Обработчик команды /start
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.reply("Привет! Введи поступление в формате:\nНазвание количество\nПример:\nсамса с курицей 5")

# Обработчик всех текстовых сообщений
@dp.message_handler()
async def process_message(message: types.Message):
    text = message.text.strip()
    
    if not text:
        return
    
    parts = text.rsplit(' ', 1)  # разделяем на название и количество
    if len(parts) != 2:
        await message.reply("❌ Неверный формат. Используй: Название количество")
        return
    
    item_name, quantity_str = parts
    try:
        quantity = int(quantity_str)
    except ValueError:
        await message.reply("❌ Количество должно быть числом")
        return

    # Проверяем и исправляем название
    correct_name = correct_item(item_name)
    if not correct_name:
        await message.reply(f"❌ Нет в прайсе: {item_name}")
        return

    price = prices[correct_name]
    total = price * quantity

    await message.reply(f"🧾 Расчёт:\n{correct_name} × {quantity} = {total}₽\n\n💰 ИТОГО: {total} ₽")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)