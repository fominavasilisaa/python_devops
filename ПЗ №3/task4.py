import asyncio

services = [
    ("сайт", 0.05, "ok"),
    ("оракул", 1.00, "ok"),
    ("почта", 0.03, "error"),
]

async def probe(name, delay, mode):
    await asyncio.sleep(delay)
    if mode == "ok":
        return "pong"
    raise ConnectionError(f"{name} недоступен")

async def check_one(service, timeout=0.2):
    name, delay, mode = service
    try:
        async with asyncio.timeout(timeout):
            await probe(name, delay, mode)
        return (name, "OK")
    except TimeoutError:
        return (name, "TIMEOUT")
    except ConnectionError:
        return (name, "ERROR")

async def audit(services, timeout=0.2):
    if not services:
        return []

    tasks = []
    for service in services:
        tasks.append(asyncio.create_task(check_one(service, timeout)))

    results = []
    for task in tasks:
        results.append(await task)

    return results

async def main():
    print(await audit(services, timeout=0.2))
    print(await audit([], timeout=0.2))

asyncio.run(main())