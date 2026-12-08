import asyncio
import time

def stamp_report():
    time.sleep(0.6)
    return "справка: дракон жив"

async def pulse():
    for number in range(6):
        print("пульс", number)
        await asyncio.sleep(0.1)

async def main():
    start = time.perf_counter()

    pulse_task = asyncio.create_task(pulse())
    report = await asyncio.to_thread(stamp_report)
    await pulse_task

    print(report)
    print("Время:", time.perf_counter() - start)

asyncio.run(main())