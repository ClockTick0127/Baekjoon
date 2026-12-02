K, N, M = map(int,input().split())

cost = K * N

if cost <= M:
    print(0)
else:
    print(cost - M)