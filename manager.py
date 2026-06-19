import json
import csv
import time
from typing import Optional
from models import Location
from geocod import YandexGeocoder


class LocationManager:
    def __init__(self, api_key: str):
        self.__locations: list[Location] = []
        self.__geocoder = YandexGeocoder(api_key)

    def add_location(self, address: str) -> None:
        """
        Запрашивает координаты через геокодер, создаёт Location и добавляет в список.
        """
        cords = self.__geocoder.get_coordinates(address)
        if cords is None:
            raise ValueError(f"Не удалось найти координаты для адреса: {address}")

        latitude, longitude = cords
        location = Location(address, latitude, longitude)
        self.__locations.append(location)

    def get_all_locations(self) -> list[Location]:
        """Возвращает копию списка локаций (инкапсуляция)."""
        return self.__locations.copy()

    def find_closest_to(self, target_lat: float, target_lon: float) -> Location | None:
        """Находит локацию из списка, ближе всего к заданной точке."""
        if not self.__locations:
            return None

        closest = None
        min_distance = float("inf")

        for loc in self.__locations:
            dist = Location._haversine(loc.latitude, loc.longitude, target_lat, target_lon)
            if dist < min_distance:
                min_distance = dist
                closest = loc

        return closest

    def export_to_json(self, filename: str) -> None:
        """Сохраняет все локации в JSON-файл."""
        data = [
            {
                "address": loc.address,
                "latitude": loc.latitude,
                "longitude": loc.longitude
            }
            for loc in self.__locations
        ]

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_csv(self, filename: str,
                      address_column: Optional[str] = 'address',
                      delimiter: str = ',',
                      encoding: str = 'utf-8',
                      delay: float = 0.5) -> None:
        """
        Загружает адреса из CSV-файла и добавляет их через геокодер с задержкой между запросами.

        :param filename: путь к CSV-файлу
        :param address_column: название колонки с адресом (если есть заголовок)
        :param delimiter: разделитель полей (по умолчанию запятая)
        :param encoding: кодировка файла
        :param delay: пауза в секундах между запросами к API
        """
        try:
            with open(filename, 'r', encoding=encoding) as f:
                # Определяем наличие заголовка
                first_line = f.readline()
                f.seek(0)
                sniffer = csv.Sniffer()
                try:
                    has_header = sniffer.has_header(first_line)
                except csv.Error:
                    has_header = False

                if has_header and address_column is not None:
                    reader = csv.DictReader(f, delimiter=delimiter)
                    if address_column not in reader.fieldnames:
                        raise ValueError(
                            f"Колонка '{address_column}' не найдена. Доступные: {reader.fieldnames}"
                        )
                    rows = list(reader)  # материализуем для подсчёта
                    total = len(rows)
                    for idx, row in enumerate(rows, 1):
                        address = row[address_column].strip()
                        if address:
                            try:
                                self.add_location(address)
                                print(f"[{idx}/{total}] Добавлен: {address}")
                            except ValueError as e:
                                print(f"Ошибка для адреса '{address}': {e}")
                            time.sleep(delay)
                        else:
                            print(f"Строка {idx} пропущена (пустой адрес)")
                else:
                    # Если заголовка нет — читаем как обычный CSV и берём первую колонку
                    reader = csv.reader(f, delimiter=delimiter)
                    rows = list(reader)
                    total = len(rows)
                    for idx, row in enumerate(rows, 1):
                        if row:
                            address = row[0].strip()
                            if address:
                                try:
                                    self.add_location(address)
                                    print(f"[{idx}/{total}] Добавлен: {address}")
                                except ValueError as e:
                                    print(f"Ошибка для адреса '{address}': {e}")
                                time.sleep(delay)
                            else:
                                print(f"Строка {idx} пропущена (пустой адрес)")

        except FileNotFoundError:
            print(f"Файл {filename} не найден.")
        except Exception as e:
            print(f"Ошибка при чтении CSV: {e}")