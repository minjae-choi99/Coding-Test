"""
2071. 평균값 구하기

3
3 17 1 39 8 41 2 32 99 2
22 8 5 123 7 2 63 7 3 46
6 63 2 3 58 76 21 33 8 1
"""

T = int(input())

for tc in range(1, T + 1):
    data = list(map(int, input().split()))
    my_mean = sum(data)/len(data)
    rem = my_mean % 1 # 소수점 자리

    if rem >= 0.5:
        my_mean = my_mean - rem + 1 # 올림
    else:
        my_mean -= rem # 내림
    print(f'#{tc} {int(my_mean)}')

