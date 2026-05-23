"""
2005. 파스칼 삼각형
1. 아이디어
i번째 줄에서(위에서 count할 때),
k번째 값은(양끝 제외) prev[k-1] + prev[k] 이다.

"""
T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for tc in range(1, T+1):
    print(f'#{tc}')

    N = int(input()) # 파스칼의 삼각형의 크기

    prev = [1] # 이전 층
    print(1, end='\n') # 첫 번째 층

    now  = [] # 현재 층(두 번째 층부터)
    for i in range(1, N): # i번쨰 삼각형(위에서 부터 count)
        now.append(1)
        for k in range(1, i): # k번째 값
            now.append(prev[k-1] + prev[k])
        now.append(1)
        print(*now)
        prev = now # 업데이트
        now = [] # 현재 값 리셋