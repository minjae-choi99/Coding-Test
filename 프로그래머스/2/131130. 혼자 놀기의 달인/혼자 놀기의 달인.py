"""
1. 아이디어
- 단순하게 idx 따라가면서 개수를 count
- 전체 cards의 index를 담은 idx list = [0, 1, ... len(cards) - 1]

- 1) 첫 번째 while문
- 남은 카드가 없을 때 까지 =>  len(idx) ! = 0 

- 2) 두 번째 while문
- 상자 그룹을 만드는 것
- 상자를 추가할 때마다 idx에서 pop으로 들어갔음을 체크

"""

def solution(cards):
    answer = 0
    
    num5cards = len(cards)

    idx = [i for i in range(num5cards)]  # 남은 상자의 idx를 담은 리스트

    counts = []
    while (len(idx) != 0):

        cnt = 1  # 그룹에 있는 상자의 개수
        front_idx = idx[0]
        idx.remove(front_idx) # 가장 앞에 있는 상자 idx 리스트에서 삭제
        first = cards[front_idx]  # 가장 앞에 있는 상자 가져오기

        card = first
        while (len(idx) != 0):
            pair = cards[card - 1]  # 상자안에 들어 있는 번호에 해당하는 card 가져오기
            if pair == first:
                break
            idx.remove(card - 1) # pair안에 들어 있는 카드의 idx 삭제
            cnt += 1
            card = pair

        if (cnt != 0):
            counts.append(cnt)

    max_1st = max(counts)
    try:
        counts.remove(max_1st)
        max_2nd = max(counts)
        answer = max_1st * max_2nd
    except ValueError:
        answer = 0        
    return answer