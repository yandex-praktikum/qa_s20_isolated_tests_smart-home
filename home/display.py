from home.sensor_client import fetch_reading


def sensor_line(sensor_id):
    try:
        reading = fetch_reading(sensor_id)
    except TimeoutError:
        return "Нет данных от датчика"
    if reading.status_code == 500:
        return "Датчик недоступен"
    return f"Датчик {sensor_id}: {reading.data['temperature']} °C"
