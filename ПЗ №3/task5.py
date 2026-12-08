import asyncio

scenarios = {
    "сундук": ["temporary", "temporary", "ok"],
    "замок": ["forbidden"],
    "мост": ["temporary", "temporary", "temporary"],
}

async def request(name, attempt):
    await asyncio.sleep(0.03)
    answers = scenarios[name]
    if attempt - 1 < len(answers):
        answer = answers[attempt - 1]
    else:
        answer = answers[-1]

    if answer == "ok":
        return "добыча: " + name
    if answer == "temporary":
        raise ConnectionError("временная ошибка")
    raise PermissionError("нет доступа")

async def retry(name, attempts=3, base_delay=0.05):
    if attempts < 1:
        raise ValueError("attempts должен быть >= 1")

    log = []
    delay = base_delay
    last_error = None

    for attempt in range(1, attempts + 1):
        log.append(attempt)
        try:
            result = await request(name, attempt)
            print("журнал попыток:", log)
            return result
        except ConnectionError as e:
            last_error = e
            if attempt < attempts:
                await asyncio.sleep(delay)
                delay *= 2
        except PermissionError:
            print("журнал попыток:", log)
            raise

    print("журнал попыток:", log)
    raise last_error

async def main():
    print(await retry("сундук"))
    try:
        await retry("замок")
    except PermissionError as e:
        print("Ошибка:", e)
    try:
        await retry("мост")
    except ConnectionError as e:
        print("Ошибка:", e)

asyncio.run(main())