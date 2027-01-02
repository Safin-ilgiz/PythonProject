from unittest.mock import patch
from external_api import convert_to_rub  # или from src.external_api import convert_to_rub, если файл в папке src


def test_convert_to_rub_ruble():
    """Транзакция в рублях возвращается сразу, запрос к API не делается."""
    transaction = {
        "operationAmount": {
            "amount": "2500.50",
            "currency": {"code": "RUB"}
        }
    }
    assert convert_to_rub(transaction) == 2500.50


@patch("external_api.requests.get")  # если модуль в src, напиши "src.external_api.requests.get"
def test_convert_to_rub_usd(mock_get):
    """Проверка конвертации USD через заглушку (Mock)."""
    # 1. Создаем фейковый ответ от API и настраиваем mock_get
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"result": 9250.0}

    transaction = {
        "operationAmount": {
            "amount": "100",
            "currency": {"code": "USD"}
        }
    }

    # 2. Вызываем функцию и проверяем результат
    result = convert_to_rub(transaction)
    assert result == 9250.0

    # 3. Убеждаемся, что запрос действительно уходил 1 раз
    mock_get.assert_called_once()


@patch("external_api.requests.get")
def test_convert_to_rub_api_error(mock_get):
    """Проверка поведения при ошибке статуса от API (например, 403 или 500)."""
    mock_get.return_value.status_code = 403

    transaction = {
        "operationAmount": {
            "amount": "100",
            "currency": {"code": "EUR"}
        }
    }

    assert convert_to_rub(transaction) == 0.0
