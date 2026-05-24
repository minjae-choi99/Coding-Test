"""
1979. 어디에 단어가 들어갈 수 있을까
"""

T = int(input()) # 테스트 케이스 개수
for tc in range(1, T+1):
    # 단어 퍼즐의 가로, 세로 길이 N, 단어의 길이 K
    N, K = map(int, input().split())

    data = [list(map(int, input().split())) for _ in range(N)] # 퍼즐 모양의 2차원 정보

    result = 0
    # 가로 체크
    for i in range(N):
        cnt = 0
        for j in range(N):
            if data[i][j] == 1:
                cnt += 1
            else:
                if cnt == K:
                    result +=1
                cnt = 0
        if cnt == K:
            result +=1

    for j in range(N):
        cnt = 0
        for i in range(N):
            if data[i][j] == 1:
                cnt += 1
            else:
                if cnt == K:
                    result +=1
                cnt = 0
        if cnt == K:
            result +=1


    print(f'#{tc} {result}')


