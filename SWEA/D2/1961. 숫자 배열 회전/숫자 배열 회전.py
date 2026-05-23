"""
1961. 숫자 배열 회전
직접 해보면 출력되는 순서가
3
1 2 3
4 5 6
7 8 9
"""

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for tc in range(1, T+1):

    N = int(input()) # N x N 행렬
    data = [list(map(str, input().split())) for _ in range(N)]

    # 정답 행렬
    # result = [[0 for _ in range(N)] for _ in range(N)]
    result1 = ""; result2 = ""; result3 = ""
    # 90' 회전
    print(f'#{tc}')
    for i in range(N): # 바뀌지 않는 값(j 입장에서) <- 즉, 이건 행, 열 인덱스를 얘기하는 것이 아니야!
        for j in range(N): # 바뀌는 값(점점 증가하는 값)
            result1 += data[N-j-1][i]
            result2 += data[N-i-1][N-j-1]
            result3 += data[j][N-i-1]
        print(result1, result2, result3)
        result1 = ""; result2 = ""; result3 = ""
