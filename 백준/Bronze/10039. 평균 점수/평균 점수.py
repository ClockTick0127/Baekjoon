total = 0

for _ in range(5):
    s = int(input())
    if s >= 40:
        total += s
    else:
        total += 40

print(total//5)