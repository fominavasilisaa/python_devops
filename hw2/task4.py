def parse_alert(line):
    parts = line.split()
    if len(parts) != 2:
        return None
    if parts[0] != "ALERT":
        return None
    try:
        val = int(parts[1])
        if val >= 0:
            return val
        return None
    except ValueError:
        return None

def first_alerts(lines, limit):
    if limit < 0:
        raise ValueError("Лимит должен быть >= 0")
    if limit == 0:
        return

    count = 0
    for line in lines:
        val = parse_alert(line)
        if val is not None and val >= 100:
            yield val
            count += 1
            if count == limit:
                break

source = iter([
    "INFO 999", "ALERT ???", "ALERT 80",
    "ALERT 140", "ALERT 210", "ALERT 999"
])

print(list(first_alerts(source, 2)))
print(next(source))

print(parse_alert("ALERT 0"))
print(parse_alert("ALERT -5"))