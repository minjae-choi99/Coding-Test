/*
[난이도 중] SW 전공 필수 > 파리퇴치(D2)
*/

# include <iostream>
# include <vector>
# include <algorithm>

using namespace std;
int check_plus(vector<vector<int>> data, int N, int M, int i, int j) {
	int sum = 0;
	// 가로
	for (int k = -(M - 1); k < M; k++) {
		if (-1 < i + k && i + k < N) {
			sum += data[i + k][j];
		}
	}
	// 세로
	for (int k = -(M - 1); k < M; k++) {
		if (-1 < j + k && j + k < N) {
			sum += data[i][j + k];
		}
	}
	sum -= data[i][j]; // 중복된 값 삭제
	
	return sum;
}

int check_diag(vector<vector<int>> data, int N, int M, int i, int j) {
	int sum = 0;
	int dx, dy;
	for (int k = -(M-1); k < M; k++) {
		dx = i + k; dy = j + k;
		if (-1 < dx && dx < N && -1 < dy && dy < N) {
			sum += data[dx][dy];
		}
		dx = i - k;
		if (-1 < dx && dx < N && -1 < dy && dy < N) {
			sum += data[dx][dy];
		}
	}
	sum -= data[i][j]; // 중복된 값 삭제

	return sum;

}


int main() {
	int N, M;
	int T; // T : Test Case 개수
	std::cin >> T;

	for (int tc = 0; tc < T; tc++) {
		cin >> N >> M;
		vector<vector<int>> data(N, vector<int>(N));

		for (int i = 0; i < N; i++) {
			for (int j = 0; j < N; j++) {
				cin >> data[i][j];
			}
		}
		int max_diag, max_x;
		int ans = 0;
		for (int i = 0; i < N; i++) {
			for (int j = 0; j < N; j++) {
				max_diag = check_plus(data, N, M, i, j);
				max_x = check_diag(data, N, M, i, j);
				ans = max({ max_diag, max_x, ans });
			}
		}

		printf("#%d %d\n", tc+1, ans);

	}

	return 0;

}