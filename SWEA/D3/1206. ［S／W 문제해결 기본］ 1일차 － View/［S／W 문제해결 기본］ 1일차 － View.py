"""
1206. View

1. 아이디어

2. 코드 흐름

for buildings: 
양 옆 2개(왼쪽 2개, 오른쪽 2개)에 대해서 가장 큰 값 찾기
=> if my > max:
cnt += (my-max)
"""

for tc in range(1, 10+1):
    N = int(input()) # 건물의 개수
    # 맨 왼쪽, 오른쪽 두 칸에 있는 건물은 항상 높이가 0
    buildings = list(map(int, input().split()))
    cnt = 0 # 확보된 조망 영역

    for i in range(2, N-2):
        my = buildings[i]
        neigh = buildings[i-2:i] # 왼쪽 2개 건물 높이
        neigh.extend(buildings[i+1:i+3]) # 오른쪽 2개 건물 높이
        max_height = max(neigh) # 이웃 중 가장 큰 건물의 높이
        if my > max_height:
            cnt += my - max_height
    print(f'#{tc} {cnt}')

