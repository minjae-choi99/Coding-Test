# "mm:ss" -> seconds 형식으로 바꿔주는 함수
def to_seconds(time):
    m = int(time[:2])
    s = int(time[3:])
    return 60 * m + s

# seconds -> "mm:ss" 형식으로 바꿔주는 함수
def seconds_to_str(time):
    m = time // 60
    s = time % 60
    
    return f'{m:02d}:{s:02d}'


def solution(video_len, pos, op_start, op_end, commands):


    video_len = to_seconds(video_len)
    pos = to_seconds(pos)
    op_start = to_seconds(op_start)
    op_end = to_seconds(op_end)

    # Check 오프닝? -> 오프닝이 끝나는 위치로 이동
    if (op_start <= pos) and (pos <= op_end):
        pos = op_end

    for command in commands:

        # 주어진 명령어 처리
        if command == "prev":
            if abs(pos) <= 10:
                pos = 0
            else:
                pos -= 10

        elif command == "next":
            if abs(video_len - pos) <= 10:
                pos = video_len
            else:
                pos += 10

        # Check 오프닝? -> 오프닝이 끝나는 위치로 이동
        if (op_start <= pos) and (pos <= op_end):
            pos = op_end

    answer = seconds_to_str(pos)  
    print(answer)
    
    return answer