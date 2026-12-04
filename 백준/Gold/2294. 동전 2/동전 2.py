n, k = map(int,input().split())
c = []

for _ in range(n):
    c.append(int(input()))

I = 10001
dp = [I] * (k + 1)
dp[0] = 0

for i in c:
    for j in range(i, k + 1):
        if dp[j - i] + 1 < dp[j]:
            dp[j] = dp[j - i] + 1

if dp[k] == I:
    print(-1)
else:
    print(dp[k])