#import sys
#sys.stdin = open("input.txt", "r")

T = int(input())  # Test case
for test_case in range(1, T + 1):
    not2 = []
    data = list(map(int, input().split()))
    for i in data:
        if i % 2 == 1:
            not2.append(i)

    print(f'#{test_case} {sum(not2)}')
