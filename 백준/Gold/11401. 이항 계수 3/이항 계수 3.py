MOD = 1000000007

def power(base, exp):
    result = 1
    base %= MOD
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % MOD
        base = (base * base) % MOD
        exp //= 2
    return result

n, k = map(int, input().split())

fact = [1] * (n + 1)
for i in range(2, n + 1):
    fact[i] = (fact[i - 1] * i) % MOD

numerator = fact[n]
denominator = (fact[k] * fact[n - k]) % MOD

answer = (numerator * power(denominator, MOD - 2)) % MOD
print(answer)