n = input().strip()
h = 10

for i in range(1, len(n)):
    if n[i] == n[i-1]:
        h += 5
    else:
        h += 10
        
print(h)