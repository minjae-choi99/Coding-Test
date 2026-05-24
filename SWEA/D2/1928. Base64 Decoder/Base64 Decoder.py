"""
1928. Base64 Decoder
"""
T = int(input())
base64_table = list("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/")
for tc in range(1, T+1):
    answer, all_6bit = "", ""
    C = input()
    for j in C:
        # 6자리 공간을 확보하고 빈자리를 0으로 채우는 2진수(Binary) 포맷팅
        j = format(base64_table.index(j), '06b')
        all_6bit += j

    for k in range(0, len(all_6bit), 8): # 8개씩 끊어서 Decoder 함.
        answer += chr(int(all_6bit[k:k+8], 2)) # int(num, 2) : 주어진 값을 2진수로 변환

    print(f'#{tc} {answer}')

