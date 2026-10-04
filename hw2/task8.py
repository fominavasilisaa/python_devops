def room_loot(items):
    count = 0
    for item in items:
        yield item
        count += 1
    return count

def raid(rooms):
    total = 0
    for room in rooms:
        count = yield from room_loot(room)
        total += count
    yield f"Итого: {total}"

rooms = iter([iter(["меч", "утка"]), iter([]), iter(["щит"])])
print(list(raid(rooms)))

print(list(raid([])))

print(list(room_loot(["утка"])))