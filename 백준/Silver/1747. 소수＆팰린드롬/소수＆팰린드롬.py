import math

def is_prime(x):
    if x < 2:
        return False
    limit = int(math.sqrt(x))
    for i in range(2, limit + 1):
        if x % i == 0:
            return False
    return True

n = int(input())
num = n

while True:
    s = str(num)
    if s == s[::-1]:
        if is_prime(num):
            print(num)
            break
    num += 1