"""
프로그래머스 - 택배 상자 꺼내기
1. 아이디어
-> 몫, 나머지로 적절히 구성하면 될 듯
-> num 기준으로 위에 있는(꺼내야 하는) 박스까지의 index 차이를 찾자

ex) 8 기준으로, 9 -> 3 -> 9 ... 이 숫자들이 반복된다.

"""

def solution(n, w, num):
    
    
    # 창고에 있는 택배 상자의 개수 n
    # 가로로 놓는 상자의 개수 w
    # 꺼내려는 택배 상자의 번호 num

    dem = num // w # num이 있는 층 번호-1 (8 입장에서, 1층)
    max_prev_stage = w * dem  # num 입장에서 바로 이전 층의 최댓값 (8입장에서, 6)

    if (num%w == 0):
        max_prev_stage -= w

    prev_left = (num - max_prev_stage) - 1 # 진행되는 방향으로 그 층에 지나쳐온 개수(8기준, 7 => 1개)
    now_left  = (w - prev_left) - 1 # 진행되는 방향으로 그 층에 남은 개수(8기준, 9,10,11,12 => 4개)

    now = (now_left + now_left) + 1 # num => 위 까지 index 차이
    prev = (prev_left + prev_left) + 1 # 아래 => num 까지 index 차이

    flag = 0
    cnt = 1 # 꺼내야 하는 상자의 총 개수
    while True:
        if flag == 0:
            num += now
        else:
            num += prev
        if num > n:
            break
        cnt += 1
        flag = 1 - flag

    return cnt