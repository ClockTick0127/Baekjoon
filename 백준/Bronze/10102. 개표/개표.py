v = int(input())

r = input().strip()

c_a = 0
c_b = 0

for i in r:
    if i == 'A':
        c_a += 1
    elif i == 'B':
        c_b += 1

if c_a > c_b:
    print('A')
elif c_b > c_a:
    print('B')
else:
    print('Tie')

