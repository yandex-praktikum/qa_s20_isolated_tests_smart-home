import json
import socket
import urllib.error
import urllib.request

BASE_URL = "http://127.0.0.1:8901"


class Response:
    """Ответ сервиса телеметрии: код статуса и разобранное тело."""

    def __init__(self, status_code, data=None):
        self.status_code = status_code
        self.data = data


def fetch_reading(sensor_id):
    """Запрашивает показания датчика у сервиса телеметрии."""
    url = f"{BASE_URL}/sensors/{sensor_id}"
    try:
        with urllib.request.urlopen(url, timeout=0.5) as raw:
            return Response(raw.status, json.loads(raw.read()))
    except urllib.error.HTTPError as error:
        return Response(error.code, json.loads(error.read()))
    except socket.timeout as error:
        # Python 3.9: getresponse() поднимает socket.timeout напрямую,
        # и это ещё не TimeoutError; нормализуем исключение клиента сами.
        raise TimeoutError(f"сервис телеметрии не ответил: {sensor_id}") from error
    except urllib.error.URLError as error:
        if isinstance(error.reason, (TimeoutError, socket.timeout)):
            raise TimeoutError(f"сервис телеметрии не ответил: {sensor_id}") from error
        raise
