import requests

def compare_copy(base, key, old_tag):
    url = f"{base}/assets/{key}"

    headers = {}

    if old_tag is not None:
        headers["If-None-Match"] = old_tag

    r = requests.head(url, headers=headers, timeout=(2, 5))

    if r.status_code == 304:
        return ("SAME", old_tag)

    if r.status_code == 200:
        return ("NEW", r.headers["ETag"])

    if r.status_code == 404:
        return ("MISSING", None)

    if r.status_code == 403:
        return ("UNKNOWN", None)

    r.raise_for_status()
#проверка
try:
    result = compare_copy("https://example.com", "test-key", None)
    print("все работает", result)
except Exception as e:
    print("Ошибка:", e)