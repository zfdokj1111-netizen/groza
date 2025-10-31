import asyncio
from datetime import datetime
import os
import threading

from aiogram import Bot, Dispatcher, F, types
from dotenv import load_dotenv
from flask import Flask
import requests


# Загружаем переменные из .env
load_dotenv()

# Получаем ключи
TG_KEY = os.getenv("TG_KEY")
API_KEY = os.getenv("API_KEY")

if not TG_KEY:
    raise ValueError("Не найден TG_KEY в переменных окружения (.env)")
if not API_KEY:
    raise ValueError("Не найден API_KEY в переменных окружения (.env)")

# Инициализируем бота и диспетчер
bot = Bot(token=TG_KEY)
dp = Dispatcher()


# --- Функция получения погоды (без изменений) ---
def get_weather():
    params = {
        "q": "Saint Petersburg",
        "appid": API_KEY,
        "units": "metric",
        "lang": "ru",
    }

    try:
        r = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params=params,
        )
        r.raise_for_status()
        data = r.json()

        weather_desc = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"].get("pressure", "н/д")
        wind_speed = data["wind"]["speed"]
        sunset_timestamp = data["sys"]["sunset"]
        sunset_time = datetime.fromtimestamp(sunset_timestamp).strftime("%H:%M")

        return (
            f"🌤 Погода: {weather_desc}\n"
            f"🌡 Температура: {temp} °C\n"
            f"💧 Влажность: {humidity} %\n"
            f"📊 Давление: {pressure} гПа\n"
            f"💨 Скорость ветра: {wind_speed} м/с\n"
            f"🌇 Закат в: {sunset_time}"
        )
    except requests.exceptions.HTTPError as e:
        return f"Ошибка API погоды: HTTP {e.response.status_code}"
    except Exception as e:
        return f"Ошибка получения погоды: {e}"


# --- Хендлеры бота ---
@dp.message(F.text == "/weather")
async def cmd_weather(message: types.Message):
    weather_info = get_weather()
    await message.answer(weather_info)


@dp.message(F.text == "/start")
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Я бот, показывающий погоду в Санкт‑Петербурге.\n"
        "Отправьте /weather, чтобы узнать погоду."
    )


# --- Фоновая задача для запуска бота ---
async def start_bot():
    """Запускает aiogram бота в фоне"""
    await dp.start_polling(bot)


# --- Flask-заглушка для Render ---
app = Flask(__name__)


@app.route("/")
def health_check():
    return "Bot is running!", 200


# --- Запуск всего вместе ---
def run_flask():
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


if __name__ == "__main__":
    # Запускаем Flask в отдельном потоке
    flask_thread = threading.Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()

    # Запускаем бота в основном asyncio-цикле
    asyncio.run(start_bot())
