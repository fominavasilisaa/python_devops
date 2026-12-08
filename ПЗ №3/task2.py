import asyncio

routes = [
    ("Борис", 0.30, 40),
    ("Кот", 0.05, 7),
    ("Зоя", 0.15, 25),
]

async def scout(name, delay, gold, finished):
    await asyncio.sleep(delay)
    finished.append(name)
    return (name, gold)

async def collect_report(routes):
    finished = []
    tasks = []
    for name, delay, gold in routes:
        coro = scout(name, delay, gold, finished)
        tasks.append(coro)

    report = await asyncio.gather(*tasks)
    return list(report), finished

async def experiment():
    finished = []
    task = asyncio.create_task(scout("Тест", 0.1, 1, finished))
    await task
    await task
    print("finished после двух await:", finished)

async def main():
    report, finished = await collect_report(routes)
    print("report:", report)
    print("finished:", finished)

    await collect_report([])
    await experiment()

asyncio.run(main())