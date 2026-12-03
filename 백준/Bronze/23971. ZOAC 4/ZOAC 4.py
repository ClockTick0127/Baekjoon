h, w, n, m = map(int,input().split())

rows = (h - 1) // (n+1) + 1
cols = (w - 1) // (m+1) + 1

r = rows * cols

print(r)