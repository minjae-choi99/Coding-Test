"""
1. 아이디어
set을 사용하면 중복이 제거된다
=> count함수를 사용해서 가장 큰 값 찾기
"""

T = int(input()) # 테스트 케이스 개수

for tc in range(1, T + 1):
    num5case = int(input())
    data = list(map(int, input().split()))
    set5data = list(set(data))
    max_freq = 0
    max_freq_list = []
    for tmp in set5data:
        freq = data.count(tmp)
        if freq > max_freq: # 현재까지의 최빈수보다 더 많이 나왔으면 업데이트
            max_freq = freq
            max_freq_list = [tmp]

        elif freq == max_freq: # 같으면 리스트에 추가
            max_freq_list.append(tmp)

    print(f'#{tc} {max(max_freq_list)}') # 최빈수가 여러 개인 경우 가장 큰 점수 출력
