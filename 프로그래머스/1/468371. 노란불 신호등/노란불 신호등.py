"""
1. 아이디어

1) 2번쨰 case에서,
각 신호등이 노란불이 되는 시간
[3,4,5  10,11,12] 
[4, 11]
[3, 7, 11]
=> 시작 점 :  1 + 초록불
=> 구간의 길이 : 노란불
=> 간격 : 빨간불 + 초록불 + 1 

yellow = [0] * 최소공배수 + 1 로 설정해서 노란색이 나오는 곳에 +1을 해주자
=> if 3 in yellow : print(위치) -> index(3) 
아니면 -1 출력

"""
import math

def solution(signals):
    num5signals = len(signals)
    
    # 각 신호등의 주기 계산
    cycles = []
    for signal in signals:
        cycles.append(sum(signal))
    
    # 전체 신호등의 주기의 최소 공배수 계산
    lcm = 1
    for cycle in cycles:
        lcm = (cycle*lcm) //math.gcd(cycle,lcm)

    # lcm + 1 까지 각 시간마다 yellow가 나오는 횟수
    num5yellow = [0] * (int(lcm)+1)
    
    for i in range(num5signals):

        first = signals[i][0]
        yellow = signals[i][1]
        dist = cycles[i]
        for k in range(yellow):
            num5yellow[first + k] += 1

        for quo in range(1, lcm// (sum(signals[i])) ):
            for k in range(yellow):
                num5yellow[first + quo * dist + k] += 1
    
    if num5signals in num5yellow:
        return num5yellow.index(num5signals) + 1
    
    else:
        return -1