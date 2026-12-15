word = input().strip().upper()
counts = [0] * 26

for char in word:
    counts[ord(char) - ord('A')] += 1

max_count = 0
result = '?'

for i in range(26):
    if counts[i] > max_count:
        max_count = counts[i]
        result = chr(i + ord('A'))
    elif counts[i] == max_count:
        result = '?'

print(result)