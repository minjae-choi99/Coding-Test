T = int(input()) # 테스트 케이스 개수

for tc in range(1, T+1):

    # 현재 x에 저장된 값은 A, y에 저장된 값은 B
    #  저장된 값이 N 초과가 되게 하려고 함
    A, B, N = map(int, input().split())

    cnt = 0 # N 초과가 되기 위한 횟수
    temp_sum = 0
    while (A <= N and B<= N):
        temp_sum = A + B
        if A>B:
            B = temp_sum
        else:
            A = temp_sum
        cnt +=1

    print(cnt)