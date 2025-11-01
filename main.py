# main.py
import asyncio
import os
import threading

from bot.bot_instance import bot, dp
from bot.handlers import *  # импортируем, чтобы зарегистрировать хендлеры
from web.app import app


async def start_bot():
    """Запускает aiogram бота в фоне"""
    await dp.start_polling(bot)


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
