# 1859. 백만 장자 프로젝트
T = int(input())  # 테스트 케이스 개수

for tc in range(T):
    N = int(input())
    data = list(map(int, input().split()))

    profit = 0 # 이익
    max_price = 0 # 뒤에서 읽었을 때 최댓값

    for price in data[::-1]:
        if price > max_price:
            max_price = price   # max_price 업데이트
        else:
            profit += max_price - price # 이익 실현

    print(f'#{tc+1} {profit}')