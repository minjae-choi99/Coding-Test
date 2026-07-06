"""
[난이도 하] SW 비전공 필수 > 중간값 찾기(D1)

"""

N = int(input())
data = list(map(int, input().split()))
data.sort()

idx = N//2

print(data[idx])
