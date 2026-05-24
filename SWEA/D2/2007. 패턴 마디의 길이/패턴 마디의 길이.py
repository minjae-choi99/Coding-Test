"""
2007. 패턴 마디의 길이
1. 아이디어
후보가 될 수 있는 마디(1~10)를 설정
-> 이것이 그 다음 마디와 동일하면 이것이 마디가 됨
ex) koreakorea에서 마디가 5인데
[0:5] == [5:10] 이면 이것이 마디다
"""
T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.

for tc in range(1, T+1):
    data = input() # 주어진 문자열(길이는 30)
    for freq in range(1, 10+1): # 마디 후보 찾기

        # 그 다음 마디와 동일하면 이것이 마디가 됨
        if data[:freq] == data[freq:2*freq]:
            print(f'#{tc} {freq}')
            break