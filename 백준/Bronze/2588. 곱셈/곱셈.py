A = int(input())
B = list(map(int, input()))

a3 = A*B[2]
a4 = A*B[1]
a5 = A*B[0]


print(a3)
print(a4)
print(a5)
print(a3 + (a4*10) + (a5*100))

