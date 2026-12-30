s, k, h = map(int, input().split())

if s + k + h >= 100:
    print("OK")
else:
    min_val = min(s, k, h)
    if min_val == s:
        print("Soongsil")
    elif min_val == k:
        print("Korea")
    else:
        print("Hanyang")