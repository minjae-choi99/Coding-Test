"""
1983. 조교의 성적 매기기

"""
grade = ['A+', 'A0', 'A-', 'B+', 'B0', 'B-', 'C+', 'C0', 'C-', 'D0']

T = int(input())

for tc in range(1, T+1):

    # N 명의 학생,
    # K : 학점을 알고싶은 학생의 번호

    N, K = map(int, input().split())
    scores = []

    for i in range(1, N+1):
        mid, final, assign = map(int, input().split())
        score = mid * 0.35 + final * 0.45 + assign * 0.2
        if i == K:
            score_k = score
        scores.append(score)

    # 몇 번째인가?
    scores.sort(reverse = True) # 내림차순
    cut = N//10 #  N//10 명의 학생들에게 동일한 평점을 부여할 수 있다.

    print(f'#{tc} {grade[scores.index(score_k)//cut]}')


