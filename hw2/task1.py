def loot_report(items):
    count = 0
    total = 0
    for item in items:
        count += 1
        total += item
    return (count, total)

print(loot_report(iter([5, 10, 20])))
print(loot_report(x * 2 for x in range(3)))
print(loot_report(iter([])))