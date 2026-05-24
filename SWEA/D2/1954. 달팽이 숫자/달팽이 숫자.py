
# 1954. 달팽이 숫자

# 달팽이 움직이는 방향(오른쪽, 아래, 왼쪽, 위)
dx = [0, 1, 0, -1]
dy = [+1, 0, -1, 0]

T = int(input())  # 테스트 케이스

for tc in range(T):
    N = int(input())
    data = [[0 for _ in range(N)] for _ in range(N)]
    cnt = 0 # 위의 dx, dy는 4를 주기로 반복됨
    x = 0; y = 0 # 현재 위치
    direction = 0
    for num in range(1, N*N + 1):
        data[x][y] = num
        nx = x + dx[direction]
        ny = y + dy[direction]
        if (nx<=-1) or (nx>=N) or (ny<=-1) or (ny>=N) or (data[nx][ny] != 0):

            direction = (direction + 1) % 4
            nx = x + dx[direction]
            ny = y + dy[direction]
        x, y = nx, ny

    print(f'#{tc+1}')
    for row in data:
        print(*row)