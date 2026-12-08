import asyncio

STOP = object()

async def parcels(n):
    for number in range(1, n + 1):
        await asyncio.sleep(0.01)
        yield number

async def deliver(number):
    await asyncio.sleep(0.05)
    if number % 5 == 0:
        raise ValueError("посылка шипит")
    return number

async def dispatch(n, workers=2, capacity=3):
    queue = asyncio.Queue(maxsize=capacity)
    result = {}

    async def worker():
        while True:
            number = await queue.get()
            try:
                if number is STOP:
                    return
                try:
                    await deliver(number)
                    result[number] = "OK"
                except ValueError:
                    result[number] = "ERROR"
            finally:
                queue.task_done()

    async with asyncio.TaskGroup() as tg:
        for _ in range(workers):
            tg.create_task(worker())

        async for number in parcels(n):
            await queue.put(number)

        for _ in range(workers):
            await queue.put(STOP)

    await queue.join()
    return result

async def main():
    print(await dispatch(12))
    print(await dispatch(0))

asyncio.run(main())