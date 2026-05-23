"""
1284. 수도 요금 경쟁
"""

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.

# A사
# : 1리터당 P원
# B사
# : 기본 요금이 Q원,
#   월간 사용량이 R리터 이하인 경우 요금은 기본 요금만 청구.
#   R 리터보다 많은 양을 사용한 경우 초과량에 대해 1리터당 S원의 요금을 더 내야 한다.
# W : 한 달간 사용하는 수도의 양

for tc in range(1, T+1):

    P,Q,R,S,W = map(int, input().split())

    # A사
    A = P * W

    # B사
    if W <= R:
        B = Q
    else:
        B = Q + S * (W - R)

    print(f'#{tc} {min(A,B)}')
