import sys
from collections import deque

# BFS/DFS로 섬 라벨링
def get_islands():
    island_num = 1
    visited = [[False] * M for _ in range(N)]
    for i in range(N):
        for j in range(M):
            if graph[i][j] == 1 and not visited[i][j]:
                q = deque([(i, j)])
                visited[i][j] = True
                graph[i][j] = island_num
                while q:
                    r, c = q.popleft()
                    for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < N and 0 <= nc < M and graph[nr][nc] == 1 and not visited[nr][nc]:
                            visited[nr][nc] = True
                            graph[nr][nc] = island_num
                            q.append((nr, nc))
                island_num += 1
    return island_num - 1

# MST (Kruskal)
def find(parent, i):
    if parent[i] == i: return i
    parent[i] = find(parent, parent[i])
    return parent[i]

def union(parent, x, y):
    x = find(parent, x)
    y = find(parent, y)
    if x != y:
        parent[y] = x
        return True
    return False

# 입력 처리
N, M = map(int, sys.stdin.readline().split())
graph = [list(map(int, sys.stdin.readline().split())) for _ in range(N)]

# 1. 섬 라벨링
island_count = get_islands()

# 2. 다리 후보 찾기 (가로/세로 탐색)
edges = []
# 가로 다리
for r in range(N):
    start = -1
    for c in range(M):
        if graph[r][c] > 0:
            if start != -1 and graph[r][c] != graph[r][start]:
                dist = c - start - 1
                if dist >= 2: edges.append((dist, graph[r][start], graph[r][c]))
            start = c
# 세로 다리 (동일 로직)
for c in range(M):
    start = -1
    for r in range(N):
        if graph[r][c] > 0:
            if start != -1 and graph[r][c] != graph[start][c]:
                dist = r - start - 1
                if dist >= 2: edges.append((dist, graph[start][c], graph[r][c]))
            start = r

# 3. 크루스칼 알고리즘
edges.sort()
parent = {i: i for i in range(1, island_count + 1)}
min_dist = 0
bridge_count = 0

for dist, u, v in edges:
    if union(parent, u, v):
        min_dist += dist
        bridge_count += 1

if bridge_count == island_count - 1:
    print(min_dist)
else:
    print(-1)