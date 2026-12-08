import requests
from unittest.mock import patch

def sign_text(base, item_id):
    url = f"{base}/sheets/{item_id}"

    r = requests.get(url, timeout=(2, 5))

    if r.status_code == 404:
        return None

    r.raise_for_status()

    card = r.json()["card"]

    if isinstance(card["short"], str) and card["short"]:
        return card["short"]

    return card["title"]

#проверка
def test_sign_text():
    payload = {"card": {"short": "Короткий", "title": "Полный"}}

    with patch("requests.get") as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = payload

        assert sign_text("http://example.com", 1) == "Короткий"

    print("все работает")


test_sign_text()