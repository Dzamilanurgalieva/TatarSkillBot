#api_key = "0U3dk7rNbdFzDaKtATmvtTom8dCoyfMl"  # ВСТАВЬТЕ API КЛЮЧ MISTRAL AI
#TOKEN = '8436675985:AAHlk0G4sRKlPNdrHfC4MiSSGO9FdLdeFAI'
from mistralai import Mistral
import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.methods import DeleteWebhook
from aiogram.types import Message

mistral_api_key = "0U3dk7rNbdFzDaKtATmvtTom8dCoyfMl"  # ВСТАВЬТЕ API КЛЮЧ MISTRAL AI
TOKEN = '8436675985:AAHlk0G4sRKlPNdrHfC4MiSSGO9FdLdeFAI'  # ВСТАВЬТЕ ТОКЕН БОТА

model = "mistral-large-latest"
client = Mistral(api_key=mistral_api_key)

#Словарь для хранения истории сообщений для каждого чата чтобы бот запоминал имя
chat_history = {}

logging.basicConfig(level=logging.INFO)
bot = Bot(TOKEN)
dp = Dispatcher()


#сстарт
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer('Привет! Я ЗИЛЯ👋💖')


#обрабатыввет сообщения
@dp.message(F.text)
async def filter_messages(message: Message):
    chat_id = message.chat.id

    #Если чат новый, инициализируем историю
    if chat_id not in chat_history:
        chat_history[chat_id] = [
            {
                "role": "system",
                "content": "Ты полезный ассистент, отвечай кратко и по делу."
            }
        ]

    #добавляет сообщения в историю чтобы бот запоминал имя
    chat_history[chat_id].append({
        "role": "user",
        "content": message.text
    })

    # Отправляем запрос в Mistral с полной историей чата
    chat_response = client.chat.complete(
        model=model,
        messages=chat_history[chat_id]
    )

    # Получаем ответ и добавляем его в историю
    response_text = chat_response.choices[0].message.content
    chat_history[chat_id].append({
        "role": "assistant",
        "content": response_text
    })

    # Ограничиваем историю, чтобы не превышать лимиты (например, 10 сообщений)
    if len(chat_history[chat_id]) > 10:
        chat_history[chat_id] = [chat_history[chat_id][0]] + chat_history[chat_id][-9:]

    # Отправляем ответ пользователю
    await message.answer(response_text, parse_mode="Markdown")


async def main():
    await bot(DeleteWebhook(drop_pending_updates=True))
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

#api_key = "0U3dk7rNbdFzDaKtATmvtTom8dCoyfMl"  # ВСТАВЬТЕ API КЛЮЧ MISTRAL AI
#TOKEN = '8436675985:AAHlk0G4sRKlPNdrHfC4MiSSGO9FdLdeFAI'
#url сервера:
#tatarskillbot.cr.cloud.ru
#id сервера:
#42890eeee529edc0b5202247868cb0e4
#secretkey сервераЖ
#1e646b720ca6ad8e3fb8c487efb6a61d
#1e646b720ca6ad8e3fb8c487efb6a61d
#docker login tatarskillbot.cr.cloud.ru -u 42890eeee529edc0b5202247868cb0e4 -p 1e646b720ca6ad8e3fb8c487efb6a61d