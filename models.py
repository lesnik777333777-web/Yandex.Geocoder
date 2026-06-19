import math

class Location:
    def __init__(self, address: str, latitude: float, longitude: float):
        self.address = address
        self.latitude = latitude
        self.longitude = longitude

    def __str__(self) -> str:
        return f"{self.address} ({self.latitude}, {self.longitude})"

    def __repr__(self) -> str:
        return f"Location('{self.address}', {self.latitude}, {self.longitude})"

    @staticmethod
    def _haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Вычисляет расстояние между двумя точками на сфере по формуле гаверсинусов.
        Возвращает расстояние в километрах.
        """
        R = 6371.0  # радиус Земли в км

        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        lon1_rad = math.radians(lon1)
        lon2_rad = math.radians(lon2)

        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad

        a = math.sin(dlat / 2) ** 2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        return R * c

    def distance_to(self, other_location: 'Location') -> float:
        """
        Считает расстояние между двумя локациями в километрах.
        """
        return self._haversine(
            self.latitude, self.longitude,
            other_location.latitude, other_location.longitude
        )


