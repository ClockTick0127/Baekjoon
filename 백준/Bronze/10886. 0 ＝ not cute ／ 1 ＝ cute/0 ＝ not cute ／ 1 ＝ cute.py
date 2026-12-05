N = int(input())
c = 0
n_c = 0
for _ in range(N):
    v = int(input())
    if v == 1:
        c += 1
    elif v == 0:
        n_c += 1

if c > n_c:
    print("Junhee is cute!")
else:
    print("Junhee is not cute!")