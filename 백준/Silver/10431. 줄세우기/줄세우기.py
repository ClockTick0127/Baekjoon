p = int(input())

for _ in range(p):
    
    arr = list(map(int, input().split()))
    case_n = arr[0]
    data = arr[1:]

    result = 0

    for i in range(20):
        for j in range(i):
            if data[j] > data[i]:
                result += 1

    print(case_n, result)