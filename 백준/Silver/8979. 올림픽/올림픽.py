n, k = map(int, input().split())
countries = []
target_medals = (0, 0, 0)

for _ in range(n):
    country_id, gold, silver, bronze = map(int, input().split())
    countries.append((gold, silver, bronze))
    if country_id == k:
        target_medals = (gold, silver, bronze)

rank = 1
for medals in countries:
    if medals > target_medals:
        rank += 1

print(rank)