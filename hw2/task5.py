from itertools import islice

def batches(items, size):
    if size <= 0:
        raise ValueError("Размер должен быть больше 0")

    iterator = iter(items)
    while True:
        batch = tuple(islice(iterator, size))
        if not batch:
            break
        yield batch

print(list(batches(iter([1, 2, 3, 4, 5]), 2)))

print(list(batches([None, 0, None], 2)))

source = iter([10, 20, 30])
print(next(batches(source, 2)))
print(next(source)) 