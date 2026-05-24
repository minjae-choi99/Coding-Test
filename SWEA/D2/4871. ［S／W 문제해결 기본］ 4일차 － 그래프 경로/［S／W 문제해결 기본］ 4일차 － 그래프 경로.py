"""
4871. [S/W 문제해결 기본] 4일차 - 그래프 경로
1. 아이디어
DFS 사용

ex)
6 5
1 4
1 3
2 3
2 5
4 6
1 6
=> 1
"""

def dfs(graph, v, visited, target):
    global is_reach
    visited[v] = True

    for i in graph[v]:
        if i == target:
            is_reach = True
            return

        if visited[i] == False:
            dfs(graph, i, visited, target)

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for tc in range(1, T+1):
    # V : 노드, E : 간선
    V, E = map(int, input().split())

    # 그래프 생성
    graph = [[] for _ in range(V+1)] # V >=1 이라서
    for _ in range(E):
        front, back = map(int, input().split())
        graph[front].append(back)

    S, G = map(int, input().split())

    visited = [False for _ in range(V+1)]

    is_reach = False

    dfs(graph, S, visited, G)

    if is_reach:
        print(f'#{tc} 1')
    else:
        print(f'#{tc} 0')
