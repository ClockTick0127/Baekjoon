t = int(input())

for _ in range(t):
    y_s = 0
    k_s = 0

    for _ in range(9):
        y, k = map(int,input().split())
        y_s += y
        k_s += k

    if y_s > k_s:
        print("Yonsei")
    elif k_s > y_s:
        print("Korea")
    else:
        print("Draw")

    