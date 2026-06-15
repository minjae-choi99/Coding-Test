"""
5097. 회전

1. 아이디어
=> 나머지 사용하면 끝~
"""
T = int(input())
for tc in range(1,T+1):
    N, M = map(int, input().split())
    data = list(map(int, input().split()))
    rem = M % N # 나머지

    print(f'#{tc} {data[rem]}')

