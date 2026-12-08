import json
import io
from urllib.parse import urlencode, parse_qs, urlparse
from urllib.request import urlopen
from unittest.mock import patch

def available_ids(base, section, phrase):
    params = urlencode({
        "section": section,
        "q": phrase
    })

    url = f"{base}/search?{params}"

    with urlopen(url, timeout=5) as response:
        data = json.load(response)

    result = []

    for item in data["items"]:
        if item["available"] == True:
            if item["id"] not in result:
                result.append(item["id"])

    result.sort()

    return result
#проверка
def test():
    data = {
        "items": [
            {"id": 25, "available": True},
            {"id": 23, "available": False},
            {"id": 24, "available": True},
            {"id": 25, "available": True},
            {"id": 20, "available": True}
        ]
    }

    with patch(__name__ + ".urlopen", return_value=io.BytesIO(json.dumps(data).encode())):
        result = available_ids("http://test.com", "Зал", "Карты")

        if result == [20, 24, 25]:
            print("тест пройден")
        else:
            print("тест не пройден")

test()