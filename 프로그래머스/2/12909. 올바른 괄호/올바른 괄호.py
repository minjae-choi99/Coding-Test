"""
1. 아이디어
- "(" 는 +1, ")"는 -1 로 생각하고
- "( )"의 쌍은 합이 0이 되는 것으로 생각

=> false인 경우
- Case1. ")"가 "("보다 더 빨리 나온 경우 
=> 합이 음수(이건 중간에 stop해줘야 함)
=> ")()(" 이런 경우가 있어서

- Case2. 괄호가 닫히지 않는 경우 -> 즉 "("가 더 많은 경우

"""

def solution(s):
    cnt  = 0
    flag = True # if 괄호가 닫혔는가?
    for i in s:
        if i == "(":
            cnt +=1
        elif i == ")":
            cnt -=1 
            if cnt < 0: # ")"가 "("보다 더 빨리 나온 경우
                flag = False
                break
    if cnt>0: # 즉 "("가 더 많은 경우
        flag = False
    
    return flag