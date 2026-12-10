/*
1. 아이디어
1) 조합으로 진행
-> N C 3 해서 M이랑 최대한 가깝게 만들기

2) 조합 => dfs 사용

*/
# include <iostream>
# include <vector>
# include <algorithm>
using namespace std;

// 카드의 개수 N(3 ≤ N ≤ 100)
// 카드의 합 M(10 ≤ M ≤ 300,000)
int N, M;
int MIN;
vector<int> card;
vector<int> arr;

// now : 현재 고른 카드 번호
// dist : 플레이어가 고른 카드의 합과 M의 차이
void func(int now, int dist) {
	if (dist < 0) { return; }

	// 기저 조건
	if (arr.size() == 3) {

		// 합이 M을 넘지 않도록
		if (MIN > dist) {
			MIN = dist;
		}
		return;
	}
	for (int i = now;i < N;i++) {
		// 가라
		arr.push_back(card[i]);
		dist -= card[i];
		func(i + 1, dist);
		// 복귀
		arr.pop_back();
		dist += card[i];
	}
}

int main() {
	cin >> N >> M;
	MIN = M;
	card.assign(N, 0);
	for (int i = 0;i < N;i++) { cin >> card[i]; }

	func(0, M);
	// M을 넘지 않으면서 M에 최대한 가까운 카드 3장의 합
	cout << M - MIN;

	return 0;
}