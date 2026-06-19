from manager import LocationManager
from config import API_KEY

def main():
    # Инициализируем LocationManager (замени на свой API-ключ)
    manager = LocationManager(API_KEY)

    addresses = [
        "Москва, ул. Льва Толстого, 16",
        "Санкт-Петербург, проспект Медике, 1",
        "Ярославль, улица Туполева, 7",
        "Нижний Новгород, улица Бехтерева, 2",
        "Москва, Красная площадь, 1",
        "Санкт-Петербург, Исаакиевская площадь, 2",
        "Воронеж, бульвар Олимпийский, 6"
    ]

    # Добавляем локации
    print("Добавляем локации:\n")
    for address in addresses:
        try:
            manager.add_location(address)
            print(f"✓ Добавлено: {address}")
        except ValueError as e:
            # Ловим ошибку и идем дальше, программа не падает
            print(f"✗ Ошибка: {e}")

            # Выводим все добавленные локации
    print("\nВсе локации:")
    for loc in manager.get_all_locations():
        print(loc)

    # Координаты центра Кремля (Москва)
    kremlin_lat = 55.7520
    kremlin_lon = 37.6175

    # Находим самую близкую локацию к Кремлю
    closest = manager.find_closest_to(kremlin_lat, kremlin_lon)
    if closest:
        print(f"\nБлижайшая локация к Кремлю ({kremlin_lat}, {kremlin_lon}):")
        print(closest)
    else:
        print("\nНе удалось найти ближайшую локацию.")

    # Сохраняем результат в locations.json
    manager.export_to_json("locations.json")
    print("\nРезультат сохранён в locations.json")


if __name__ == "__main__":
    main()