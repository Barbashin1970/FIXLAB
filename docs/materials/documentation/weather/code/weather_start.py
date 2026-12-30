# Все данные учебные. Порог 12 м/с условный.
temperature = -15
wind_speed = 8.5
print(f"Температура: {temperature} °C")
print(f"Ветер: {wind_speed} м/с")
if wind_speed >= 12:
    print("Сигнал: REVIEW")
else:
    print("Сигнал: NORMAL")
