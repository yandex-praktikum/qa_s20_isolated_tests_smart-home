from unittest.mock import patch

import pytest


def block_connection(address):
    pytest.fail(f"сетевой guard: попытка соединения с {address}")


@pytest.fixture(autouse=True)
def network_guard():
    with patch("socket.socket.connect", side_effect=block_connection):
        yield
