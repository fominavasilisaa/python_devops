import requests
from unittest.mock import patch, Mock

def place_order(base, ref, text, key):
    url = f"{base}/orders"

    r = requests.post(
        url,
        json={"ref": ref, "text": text},
        headers={"Idempotency-Key": key},
        timeout=(2, 5)
    )

    if r.status_code == 409:
        raise ValueError("Этот ключ уже занят другим заказом")

    r.raise_for_status()
    return r.json()["id"]
#проверка
def test():
    response = Mock()
    response.status_code = 201
    response.json.return_value = {"id": 1213}

    with patch("requests.post", return_value=response):
        try:
            result = place_order("http://test.com", 413, "Пересъёмка", "order-413")

            if result == 1213:
                print("тест пройден")
            else:
                print("тест не пройден")

        except Exception as e:
            print("ошибка:", e)

test()