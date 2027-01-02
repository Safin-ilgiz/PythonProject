import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("EXCHANGERATE_API_KEY")


def convert_to_rub(transaction: dict) -> float:
    """Принимает транзакцию и возвращает её сумму в рублях (float)."""
    operation_amount = transaction.get("operationAmount", {})
    amount = float(operation_amount.get("amount", 0.0))
    currency = operation_amount.get("currency", {}).get("code", "RUB")

    if currency == "RUB":
        return amount

    url = 'https://api.apilayer.com/exchangerates_data/convert'
    headers = {"apikey": API_KEY}
    params = {
        "from": currency,
        "to": "RUB",
        "amount": amount,
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        if response.status_code == 200:
            data = response.json()
            return float(data["result"])
        else:
            print(f"Ошибка API: статус {response.status_code}")
            return 0.0
    except requests.RequestException as e:
        print(f"Ошибка соединения: {e}")
        return 0.0




