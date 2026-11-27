import sys
input = sys.stdin.readline

N, M = map(int, input().split())
# 요청하신 대로 0-based indexing 방식으로 입력 변경
MAP = [list(map(int, input().split())) for _ in range(N)]

houses, chickens = [] , []
# 인덱스가 0부터 시작하므로 range(N)으로 변경
for i in range(N):
    for j in range(N):
        if MAP[i][j] == 1: houses.append((j, i))
        if MAP[i][j] == 2: chickens.append((j, i))

C, H = len(chickens), len(houses)
dist = [[0]*C for _ in range(H)]
for h in range(H):
    for c in range(C):
        # 좌표 차이의 절댓값은 인덱스가 0부터 시작하든 1부터 시작하든 결과가 같습니다.
        dist[h][c] = abs(chickens[c][0] - houses[h][0]) + abs(chickens[c][1] - houses[h][1])

best = [float('inf')] # 더 안전하게 무한대로 설정
hs = [float('inf')] * H

def dfs(hs, start, count, best):
    if count == M:
        best[0] = min(best[0], sum(hs))
        return
    
    for c in range(start, C):
        _hs = [0] * H # 새로운 리스트 생성
        for h in range(H):
            _hs[h] = min(hs[h], dist[h][c])
        dfs(_hs, c+1, count+1, best)

dfs(hs, 0, 0, best)
print(best[0])