import os
from dotenv import load_dotenv, find_dotenv

# Эта функция покажет, нашел ли dotenv файл .env и где он лежит
print(f"🔍 dotenv нашел файл по пути: {find_dotenv()}")

load_dotenv()

API_KEY = os.getenv("YANDEX_API_KEY")

# Эта строчка покажет, видит ли Python твою переменную
print(f"🔑 Python видит ключ? {bool(API_KEY)}")

if not API_KEY:
    raise RuntimeError("Не найден YANDEX_API_KEY в файле .env")