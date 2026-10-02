def piggy_bank(start=0):
    balance = start
    while True:
        action = yield balance
        if action == "stop":
            return balance
        if isinstance(action, (int, float)):
            if balance + action >= 0:
                balance += action

bank = piggy_bank(5)

print(next(bank))
print(bank.send(10))
print(bank.send(-20))
print(bank.send(-4))
print(next(bank))

try:
    bank.send("stop")
except StopIteration as exc:
    print("Финальный баланс из StopIteration:", exc.value)