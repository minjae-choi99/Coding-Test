"""
1. 아이디어
단순하게,
파리채를 for문으로 다 하는 건?
"""
T = int(input()) # 테스트 케이스 개수
for tc in range(1, T+1):

    N, M = map(int, input().split()) # N : 배열 크기, M : 파리채의 크기
    data = [list(map(int, input().split())) for _ in range(N)]

    max_dead = 0 # 가장 많이 죽인 파리 개수
    for row in range(N-M+1): # 가로
        for col in range(N-M+1): # 세로
            dead = 0
            for i in range(M):
                for j in range(M):
                    dead += data[row + i][col+j]
            if dead > max_dead:
                max_dead = dead # max 업데이트

    print(f'#{tc} {max_dead}')
