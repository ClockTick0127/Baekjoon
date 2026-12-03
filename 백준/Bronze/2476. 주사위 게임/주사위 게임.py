T = int(input())

N = 0
for _ in range(T):
    a, b, c = map(int,input().split())
    cost = 0
    if a == b == c :
        cost = 10000 + a * 1000
    elif a == b or a == c:
        cost = 1000 + a * 100
    elif b == c:
        cost = 1000 + b * 100
    else:
        cost = max(a, b, c) * 100
    if cost > N:
        N = cost
print (N)
    