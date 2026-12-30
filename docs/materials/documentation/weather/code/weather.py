"""Учебный классификатор показаний, не метеорологическое предупреждение."""
import math

LIMIT = 12.0  # Условный порог учебного сценария.


def classify_wind(speed):
    if type(speed) not in (int, float):
        return "UNKNOWN"
    if (type(speed) is float and not math.isfinite(speed)) or speed < 0:
        return "UNKNOWN"
    if speed >= LIMIT:
        return "REVIEW"
    return "NORMAL"


def main():
    temperature = -15  # Синтетическое значение, °C.
    try:
        wind_speed = float(input("Скорость ветра, м/с (пример 8.5): "))
    except ValueError:
        print("Сигнал: UNKNOWN")
        return
    print(f"Температура (учебная): {temperature} °C")
    print(f"Ветер: {wind_speed} м/с")
    print(f"Сигнал: {classify_wind(wind_speed)}")


if __name__ == "__main__":
    main()
