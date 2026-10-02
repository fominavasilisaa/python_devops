import os

def clean_lines(path):
    with open(path, encoding="utf-8") as source:
        for line in source:
            cleaned = line.strip()
            if cleaned:
                yield cleaned

def first_line(path):
    gen = clean_lines(path)
    try:
        return next(gen, None)
    finally:
        gen.close()

file_name = "clues.txt"
with open(file_name, "w", encoding="utf-8") as f:
    f.write("  утка \n\nследов нет\n")

print(list(clean_lines(file_name)))
print(first_line(file_name))

# Удаление тестового файла
os.remove(file_name)