"""
1974. 스도쿠 검증

1. 아이디어
각 row, col, block(3x3) 돌면서 set의 크기가 9인지 아닌지 파악!
"""

T = int(input()) # 테스트 케이스 개수
reference = {1,2,3,4,5,6,7,8,9}
for tc in range(1, T+1):
    data = [list(map(int, input().split())) for _ in range(9)]
    isSatis = True
    for row in data:
        set_row = set(row)
        if len(set_row) != 9 and set_row != reference:
            isSatis = False

    for col in zip(*data):
        set_col = set(col)
        if len(set_col) != 9 and set_col != reference:
            isSatis = False

    for i in [0, 3, 6]:
        for j in [0, 3, 6]:
            block = [] # 3x3 block 행렬
            for r in range(i, i + 3):
                for c in range(j, j + 3):
                    block.append(data[r][c])

            if len(set(block)) != 9:
                isSatis = False

    if isSatis:
        print(f'#{tc} 1')
    else:
        print(f'#{tc} 0')
