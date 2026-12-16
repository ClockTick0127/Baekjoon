n = int(input())
ch = []

for _ in range(n):
    ch.append(input().strip())

idx1 = ch.index("KBS1")
idx2 = ch.index("KBS2")

if idx2 == 0 and idx1 == 1:
    print("3")
elif idx1 < idx2:
    result = []
    for _ in range(idx1):
        result.append("1")
    for _ in range(idx1):
        result.append("4")
    for _ in range(idx2):
        result.append("1")
    for _ in range(idx2 - 1):
        result.append("4")
    print("".join(result))
else:
    result = []
    for _ in range(idx2):
        result.append("1")
    for _ in range(idx2):
        result.append("4")
    for _ in range(idx1):
        result.append("1")
    for _ in range(idx1):
        result.append("4")
    print("".join(result))