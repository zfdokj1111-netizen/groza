from datetime import datetime

from config import API_KEY
import requests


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
