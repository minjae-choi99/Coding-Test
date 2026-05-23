"""
1226. [S/W 문제해결 기본] 7일차 - 미로1
1. 아이디어
dfs 사용
visited는 1로 check하면 됨

"""

def dfs(graph, x, y):
    global is_reach

    # 주어진 범위를 벗어 나는가?
    if (x<=-1 or x>=16 or y<=-1 or y>=16):
        return

    # 도착점인가?
    if (graph[x][y] == 3):
        is_reach = True
        return

    # 벽이거나 이미 도착점에 도착한 경우?
    if (graph[x][y] == 1 or is_reach == True):
        return

    graph[x][y] = 1

    dfs(graph, x-1, y)
    dfs(graph, x+1, y)
    dfs(graph, x, y-1)
    dfs(graph, x, y+1)

    return

for _ in range(10):

    tc = int(input())
    # 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
    
    # 16 x 16 graph 생성
    # 1은 벽, 0은 길
    # 2는 출발점, 3은 도착점
    graph = [list(map(int, input().rstrip())) for _ in range(16)]
    x = 0; y = 0
    for i in range(16):
        for j in range(16):
            if graph[i][j] == 2:
                x = i; y = j
                break
    
    # 도착점에 도착했는가?
    is_reach = False
    dfs(graph, x, y)
    if is_reach:
        print(f'#{tc} 1')
    else:
        print(f'#{tc} 0')
