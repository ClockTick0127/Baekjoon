n = int(input())

for _ in range(n):
    a = input().strip()
    s = 0
    r = 0

    for i in a:
        if i == 'O':
            s += 1
            r += s
        else:
            s = 0
    print(r)