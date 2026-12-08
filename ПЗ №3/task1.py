import asyncio
import time

order = [("эспрессо", 0.3), ("чай", 0.2), ("какао", 0.4)]

async def brew(name, delay):
    print(f"Готовим: {name}")
    await asyncio.sleep(delay)
    print(f"Готово: {name}")
    return name

async def make_order(order, concurrent=False):
    if not order:
        return []

    if concurrent:
        tasks = []
        for name, delay in order:
            task = asyncio.create_task(brew(name, delay))
            tasks.append(task)

        results = []
        for task in tasks:
            result = await task
            results.append(result)
        return results
    else:
        results = []
        for name, delay in order:
            result = await brew(name, delay)
            results.append(result)
        return results

async def main():
    start = time.perf_counter()
    await make_order(order)
    print("Последовательно:", time.perf_counter() - start)

    start = time.perf_counter()
    await make_order(order, concurrent=True)
    print("Параллельно:", time.perf_counter() - start)

asyncio.run(main())