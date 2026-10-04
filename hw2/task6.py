from itertools import groupby

def mood_runs(moods):
    for key, group in groupby(moods):
        count = 0
        for _ in group:
            count += 1
        yield (key, count)

moods = iter(["спит", "спит", "орёт", "ест", "ест", "спит"])
print(list(mood_runs(moods)))

print(list(mood_runs(["ест", "ест", "ест"])))