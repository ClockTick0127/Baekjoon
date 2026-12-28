n = int(input())
min_diff = 5
min_title = ""

for _ in range(n):
    title, diff = input().split()
    diff = int(diff)
    if diff < min_diff:
        min_diff = diff
        min_title = title

print(min_title)