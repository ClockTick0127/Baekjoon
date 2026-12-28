n, game = input().split()
n = int(n)

players = set()
for _ in range(n):
    players.add(input().strip())

count = len(players)

if game == "Y":
    print(count // 1)
elif game == "F":
    print(count // 2)
elif game == "O":
    print(count // 3)