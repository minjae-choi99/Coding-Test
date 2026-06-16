"""
프로그래머스 - 유연근무제
1. 아이디어

2. 코드 흐름
for 사람:
for 7일 :
check 토 or 일 ?
check 출근 약속 지켰는가?

"""

# 주어진 시간 형식(h*100 + m)을 분 형식으로 바꾸는 코드
def to_minute(time):
    h = time // 100
    m = time % 100
    return h * 60 + m

def solution(schedules, timelogs, startday):
    dup_day7 = [1,2,3,4,5,6,7,1,2,3,4,5,6]
    # day7 : startday부터 시작해서 7일
    day7 = dup_day7[startday-1 : startday-1 + 7]

    cnt = 0 # 상품을 받을 직원의 수(= 자신이 설정한 희망 출근 시간을 맞춘 직원의 수)
    for people in range(len(schedules)):
        is_satisfy = True # 자신이 설정한 출근 시간 + 10 까지 출근했는가?
        time_limit = to_minute(schedules[people]) + 10

        for i in range(7):
            day = day7[i]

            if day==6 or day==7:
                continue
            if to_minute(timelogs[people][i]) > time_limit:
                is_satisfy = False
                break

        if is_satisfy:
            cnt += 1

    return cnt