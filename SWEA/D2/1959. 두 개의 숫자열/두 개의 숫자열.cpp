/*
[난이도 중] SW 전공 필수 > 두 개의 숫자열(D2)
*/

# include <iostream>
# include <vector>
# include <algorithm>

using namespace std;

int main() {
	int T; // T : Test Case 개수
	int N, M;
	int mul;

	std::cin >> T;

	for (int tc = 0; tc < T; tc++) {

		cin >> N >> M;
		vector<int> Ai(N);
		vector<int> Bi(M);

		for (int i = 0; i < N; i++) {
			cin >> Ai[i];
		}
		for (int i = 0; i < M; i++) {
			cin >> Bi[i];
		}

		int ans = 0;
		if (N < M) {
			for (int i = 0; i < (M - N + 1); i++) {
				mul = 0;
				for (int k = 0; k < N; k++) {
					mul += Ai[k] * Bi[i + k];
				}
				ans = max(mul, ans);
			}

		}

		else {
			for (int i = 0; i < (N - M + 1); i++) {
				mul = 0;
				for (int k = 0; k < M; k++) {
					mul += Ai[i + k] * Bi[k];
				}
				ans = max(mul, ans);
			}
		}
		printf("#%d %d\n", tc + 1, ans);
	}
	return 0;

}