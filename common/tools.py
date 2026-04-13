def kelvin_to_celsius(kelvin_value: float) -> float:
    """
    Konwertuje temperaturę z Kelvina na stopnie Celsjusza.
    Zwraca wynik zaokrąglony do pełnej cyfry przed przecinkiem.
    """
    return round(kelvin_value - 273.15, 0)

def ms_to_kmh(speed_ms: float) -> float:
    """
    Konwertuje prędkość z metrów na sekundę na kilometry na godzinę.
    Zwraca wynik zaokrąglony do 2 miejsc po przecinku.
    """
    return round(speed_ms * 3.6, 2)

