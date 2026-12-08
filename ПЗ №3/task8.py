import asyncio

class TicketOffice:
    def __init__(self, tickets):
        self.tickets = tickets
        self.lock = asyncio.Lock()

    async def buy(self):
        async with self.lock:
            if self.tickets == 0:
                return False
            await asyncio.sleep(0)
            self.tickets -= 1
            return True

async def main():
    office = TicketOffice(5)
    results = await asyncio.gather(*(office.buy() for _ in range(20)))
    print(sum(results), office.tickets)

asyncio.run(main())