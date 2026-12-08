import asyncio

members = [
    ("маг", 0.4, False),
    ("танк", 0.1, True),
    ("лекарь", 0.6, False),
]

async def prepare(name, delay, fail, started, cleaned):
    started.append(name)
    try:
        await asyncio.sleep(delay)
        if fail:
            raise RuntimeError(f"{name} провалился")
        return name
    finally:
        cleaned.append(name)

async def run_raid(members):
    started = []
    cleaned = []
    results = []
    error_occurred = False

    try:
        async with asyncio.TaskGroup() as tg:
            tasks = []
            for name, delay, fail in members:
                task = tg.create_task(prepare(name, delay, fail, started, cleaned))
                tasks.append(task)

        for task in tasks:
            results.append(task.result())

    except* RuntimeError as eg:
        error_occurred = True
        for e in eg.exceptions:
            print("Ошибка:", e)

    if error_occurred:
        return None, started, cleaned
    return results, started, cleaned

async def main():
    print("Рейд с провалом")
    result = await run_raid(members)
    print("Результат:", result)

    safe = [("маг", 0.4, False), ("танк", 0.1, False), ("лекарь", 0.6, False)]
    print("\nУспешный рейд")
    result = await run_raid(safe)
    print("Результат:", result)

    print("\nПустая команда")
    result = await run_raid([])
    print("Результат:", result)

asyncio.run(main())