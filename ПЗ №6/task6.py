import requests

def release_state(base, run_id, sha):
    url = f"{base}/runs/{run_id}"

    r = requests.get(url, timeout=(2, 5))

    if r.status_code != 200:
        return "UNKNOWN"

    run = r.json()

    if run["head_sha"] != sha:
        return "UNKNOWN"

    status = run["status"]
    conclusion = run["conclusion"]

    if status in ("queued", "in_progress") and conclusion is None:
        return "WAIT"

    if status == "completed":
        if conclusion in ("failure", "cancelled", "timed_out"):
            return "HOLD"

        if conclusion != "success":
            return "UNKNOWN"

    else:
        return "UNKNOWN"

    query = 'up{job="maps"}'

    r = requests.get(
        f"{base}/api/v1/query",
        params={"query": query},
        timeout=(2, 5)
    )

    if r.status_code != 200:
        return "UNKNOWN"

    data = r.json()

    if data["status"] != "success":
        return "UNKNOWN"

    if data["data"]["resultType"] != "vector":
        return "UNKNOWN"

    rows = data["data"]["result"]

    instances = ["maps-a", "maps-b", "maps-c"]

    success = 0
    failure = 0

    for instance in instances:
        found = []

        for row in rows:
            if row["metric"]["instance"] == instance:
                found.append(row)

        if len(found) == 1:
            value = found[0]["value"][1]

            if value == "1":
                success += 1

            elif value == "0":
                failure += 1

    if success >= 2:
        return "READY"

    if failure >= 2:
        return "HOLD"

    return "UNKNOWN"
#проверка
try:
    result = release_state(
        "https://example.com",
        "123",
        "abc123"
    )
    print("все работает")

except Exception as e:
    print("ошибка:", e)