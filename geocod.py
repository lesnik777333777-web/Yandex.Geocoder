import requests

class YandexGeocoder:
    url = "https://geocode-maps.yandex.ru/1.x"

    def __init__(self, __api_key: str, base_url: str = None):
        if not __api_key or not __api_key.strip():
            raise ValueError("API key cannot be empty")
        self.__api_key = __api_key
        self.base_url = base_url or self.url
        self.__cache = {}

    def get_coordinates(self, address: str) -> tuple[float, float] | None:
        # Нормализуем адрес для более эффективного кэширования
        normalized = address.strip().lower()

        # Проверяем кэш
        if normalized in self.__cache:
            return self.__cache[normalized]

        params = {
            "apikey": self.__api_key,
            "geocode": address,
            "format": "json",
            "lang": "ru_RU"
        }

        try:
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            feature_member = data["response"]["GeoObjectCollection"]["featureMember"]
            if not feature_member:
                result = None
            else:
                pos_str = feature_member[0]["GeoObject"]["Point"]["pos"]
                lon, lat = map(float, pos_str.split(" "))
                result = (lat, lon)

            # Сохраняем результат (даже если None) в кэш
            self.__cache[normalized] = result
            return result

        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            return None
        except (KeyError, IndexError, ValueError) as e:
            print(f"Parse error: {e}")
            return None



