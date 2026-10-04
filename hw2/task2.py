class DungeonIterator:
    def __init__(self, rooms):
        self.rooms = rooms
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.rooms):
            raise StopIteration
        room = self.rooms[self.index]
        self.index += 1
        return room

class Dungeon:
    def __init__(self, rooms):
        self.rooms = tuple(rooms)

    def __iter__(self):
        return DungeonIterator(self.rooms)

dungeon = Dungeon(["скелет", "сундук", "выход"])
a, b = iter(dungeon), iter(dungeon)

print(next(a))
print(next(a))
print(next(b))
print(list(a))
print(list(b))