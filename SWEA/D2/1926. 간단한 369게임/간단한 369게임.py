"""
1926. 간단한 369 게임.
"""

N = int(input()) # 1~N까지의 숫자
game_num = ["3", "6", "9"]

for num in range(1, N+1):
    num = str(num)
    cnt = 0
    for criteria in game_num: # 3,6,9 개수 확인
        cnt += num.count(criteria)

    if cnt != 0:
        print(cnt * '-', end = ' ') # 3,6,9가 있으면 박수('-') 출력
    else:
        print(int(num), end =' ')
