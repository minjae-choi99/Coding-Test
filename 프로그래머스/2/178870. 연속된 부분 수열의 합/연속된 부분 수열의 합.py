"""
1. 아이디어

left = sequence[0] 
right = sequence[-1]
반복문 돌면서

for i in range(len(sequence)):
for j in range(i, len(sequence)):

sum(sequence[i:j+1]) 체크 
1) sum(sum(sequence[i:j+1])) == k 
=> right = sequence[j]
=> j-i < length(answer)
answer = sequence[i:j+1]


=> 위의 처럼 하면 시간초과 에러가 나온다!

투 포인터? 이걸 사용하면 된다네
sum()>k => left +=1
sum()<k => right +=1
sum()=k and 길이가 짧으면 => left, right 업데이트
"""

def solution(sequence, k):
    answer = [0, len(sequence)]
    left = 0
    right = 0
    s = 0
    for right in range(len(sequence)):
        s += sequence[right]
            
        while s > k:
            s -= sequence[left]
            left += 1
        
        if s==k:
            if right - left < answer[1] - answer[0]:
                answer = [left, right]

        
    return answer