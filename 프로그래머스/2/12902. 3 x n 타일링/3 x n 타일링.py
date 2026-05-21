"""
1. 아이디어

"""

def solution(n):
    answer = [3, 11]
    if n%2 != 0 :
        return 0 # n이 홀수이면 만들 수 없다
    
    quo = n//2
    if quo<=2: # n=2,4인 경우, 3, 11 그냥 출력
        return answer[-1]
    
    ##
    for idx in range(3, quo+1) :
        answer.append((answer[-1] * 3 + sum(answer[0:-1] * 2) + 2)%1000000007)
    
    
    return answer[-1]