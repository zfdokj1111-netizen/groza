from aiogram import F
from aiogram.types import Message

from .bot_instance import dp
from .weather import get_weather


@dp.message(F.text == "/weather")
async def cmd_weather(message: Message):
    weather_info = get_weather()
    await message.answer(weather_info)


@dp.message(F.text == "/start")
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я бот, показывающий погоду в Санкт‑Петербурге.\n"
        "Отправьте /weather, чтобы узнать погоду."
    )
