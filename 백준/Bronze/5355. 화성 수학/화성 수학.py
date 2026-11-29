N = int(input())

for i in range(N):
    arr = input().split()
    num = float(arr[0])

    for l in arr[1:]:
        if l == '@':
            num *= 3
        elif l == '%':
            num += 5
        elif l == '#':
            num -= 7

    print(f"{num:.2f}")