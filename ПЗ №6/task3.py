import json
import io
from urllib.request import urlopen
from urllib.parse import urlencode
from unittest.mock import patch

def first_seen(base):
    url = f"{base}/feed"
    result = []
    seen = set()

    while url is not None:
        with urlopen(url, timeout=5) as response:
            data = json.load(response)

        for item in data["items"]:
            item_id = item["id"]
            if item_id not in seen:
                result.append(item_id)
                seen.add(item_id)

        cursor = data["next_cursor"]
        url = None if cursor is None else f"{base}/feed?{urlencode({'cursor': cursor})}"

    return result
#проверка
def test():
    pages = [
        {"items": [{"id": 25}, {"id": 23}], "next_cursor": "p2"},
        {"items": [{"id": 23}, {"id": 24}], "next_cursor": None}
    ]

    responses = [io.BytesIO(json.dumps(p).encode()) for p in pages]

    with patch(__name__ + ".urlopen", side_effect=responses):
        result = first_seen("http://test.com")

        if result == [25, 23, 24]:
            print("тест пройден")
        else:
            print("тест не пройден", result)
test()