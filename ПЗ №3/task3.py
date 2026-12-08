import asyncio

passengers = ["Гоблин-" + str(i) for i in range(1, 9)]

async def teleport_all(passengers, limit=3):
    if limit < 1:
        raise ValueError("limit должен быть >= 1")

    if not passengers:
        return [], 0

    sem = asyncio.Semaphore(limit)
    active = 0
    peak = 0
    arrived = []

    async def goblin(name):
        nonlocal active, peak
        async with sem:
            active += 1
            if active > peak:
                peak = active
            try:
                await asyncio.sleep(0.1)
                arrived.append(name)
            finally:
                active -= 1

    tasks = []
    for name in passengers:
        tasks.append(asyncio.create_task(goblin(name)))

    for task in tasks:
        await task

    return arrived, peak

async def main():
    arrived, peak = await teleport_all(passengers, limit=3)
    print(arrived)
    print("peak:", peak)

    print(await teleport_all(["Шаман"], limit=1))
    print(await teleport_all([], limit=3))

asyncio.run(main())