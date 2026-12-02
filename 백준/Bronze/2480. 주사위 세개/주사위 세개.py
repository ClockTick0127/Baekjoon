a, b, c = map(int, input().split())

if a == b == c:
    r = 10000 + a * 1000
    print(r)
elif a == b or a == c:
    r = 1000 + a * 100
    print(r)
elif b == c:
    r = 1000 + b * 100
    print(r)
else:
    r = max(a, b, c) * 100
    print(r)
    