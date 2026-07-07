/*
[난이도 중] SW 전공 필수 > 숫자 배열 회전(D2)
*/

# include <iostream>
# include <vector>
# include <algorithm>

using namespace std;

int main() {
	int T; // T : Test Case 개수
	int N;
	std::cin >> T;

	for (int tc = 0; tc < T; tc++) {
		cin >> N;
		vector<vector<string>> data(N, vector<string>(N));

		for (int i = 0; i < N; i++) {
			for (int j = 0; j < N; j++) {
				cin >> data[i][j];
			}
		}

		string result1 = ""; string result2 = ""; string result3 = "";
		cout << "#" << tc+1 << endl;
		for (int i = 0; i < N; i++) {
			for (int j = 0; j < N; j++) {
				result1 += data[N - j - 1][i];
				result2 += data[N - i - 1][N - j - 1];
				result3 += data[j][N - i - 1];
			}
			cout << result1 << " " << result2 << " " << result3 << endl;
			result1 = ""; result2 = ""; result3 = "";
		}
	}

	return 0;

}