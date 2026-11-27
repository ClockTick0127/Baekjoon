from collections import deque

def bfs(x, y):
    # 큐 초기화 및 시작 위치 삽입
    queue = deque()
    queue.append((x, y))
    
    # 방문 처리 (1을 0으로 바꾸어 다시 방문하지 않도록 함)
    graph[x][y] = 0 
    count = 1 # 현재 단지의 집 수 초기화

    # 상, 하, 좌, 우 이동을 위한 방향 벡터
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    while queue:
        cx, cy = queue.popleft()

        # 현재 위치에서 네 방향으로 위치 확인
        for i in range(4):
            nx = cx + dx[i]
            ny = cy + dy[i]

            # 지도를 벗어나지 않고, 집(1)이 있는 곳이라면 탐색
            if 0 <= nx < N and 0 <= ny < N and graph[nx][ny] == 1:
                graph[nx][ny] = 0 # 방문 처리
                queue.append((nx, ny))
                count += 1
                
    return count

# 1. 데이터 입력받기 (sys 제외)
N = int(input())
# 문자열 형태의 입력을 리스트로 변환 (예: "01101" -> [0, 1, 1, 0, 1])
graph = [list(map(int, input())) for _ in range(N)]

complex_sizes = [] # 각 단지의 집 수를 저장할 리스트

# 2. 지도 전체를 순회하며 탐색 시작점 찾기
for i in range(N):
    for j in range(N):
        # 집(1)을 발견하면 BFS 탐색 시작
        if graph[i][j] == 1:
            complex_sizes.append(bfs(i, j))

# 3. 오름차순 정렬
complex_sizes.sort()

# 4. 결과 출력
print(len(complex_sizes))
for size in complex_sizes:
    print(size)