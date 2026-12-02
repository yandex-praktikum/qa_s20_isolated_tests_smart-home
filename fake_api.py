"""Локальный фейк-API сервиса телеметрии умного дома.

Запуск: python fake_api.py — служит на http://127.0.0.1:8901
Остановка: Ctrl+C. Для изолированных тестов этот сервис не нужен.
"""
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        sensor = self.path.rsplit("/", 1)[-1]
        if sensor == "slow":
            time.sleep(2)
            body = {"sensor": "slow", "temperature": "19.0"}
            code = 200
        elif sensor == "broken":
            body = {"error": "internal"}
            code = 500
        else:
            body = {"sensor": sensor, "temperature": "21.5"}
            code = 200
        self.send_response(code)
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8901), Handler).serve_forever()
