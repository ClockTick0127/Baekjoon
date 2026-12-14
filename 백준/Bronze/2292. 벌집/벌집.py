n = int(input())

max_room = 1
count = 1

while n > max_room:
    max_room += 6 * count
    count += 1

print(count)