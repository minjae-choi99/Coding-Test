"""
2063. 중간값 찾기
1. 아이디어
sort()하고 len(data)//2 인 곳이 중간값이다.
"""
N = int(input())
data = list(map(int, input().split()))
idx2mid = N//2 # 중간값에 대한 idex
data.sort()
print(data[idx2mid])