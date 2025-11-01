import os

from dotenv import load_dotenv


load_dotenv()

TG_KEY = os.getenv("TG_KEY")
API_KEY = os.getenv("API_KEY")

if not TG_KEY:
    raise ValueError("Не найден TG_KEY в переменных окружения (.env)")
if not API_KEY:
    raise ValueError("Не найден API_KEY в переменных окружения (.env)")
