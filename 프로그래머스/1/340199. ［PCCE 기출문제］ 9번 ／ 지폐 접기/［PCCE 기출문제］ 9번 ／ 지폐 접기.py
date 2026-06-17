"""
프로그래머스 - 지폐 접기
1. 아이디어
접어야 하는 횟수만 생각하므로 -> 90도 회전하는 건 신경 안 써도 된다

2. 코드 흐름
while max(Wallet) >= max(bill)

    Do 큰 값에 대해서 반으로 접자.

"""

def solution(wallet, bill):
    cnt = 0 # 지폐를 반으로 접는 횟수

    while (min(wallet)<min(bill)) or (max(wallet)<max(bill)):
        cnt +=1
        if bill[0] >= bill[1]:
            bill[0]//=2
        else:
            bill[1]//=2
    
    return cnt