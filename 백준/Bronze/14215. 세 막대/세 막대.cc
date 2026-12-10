# include <iostream>
# include <algorithm>

using namespace std;

int main() {
	int sides[3];
	cin >> sides[0] >> sides[1] >> sides[2];
	sort(sides, sides + 3);
	// 삼각형의 성립 조건
	// 가장 긴변 < 나머지 두 변의 길이의 합
	if (sides[2] >= sides[0] + sides[1]) {

		// 해당 삼각형에서 나올 수 있는 가장 긴 변의 길이
		sides[2] = sides[0] + sides[1] - 1;
	}
	cout << sides[0] + sides[1] + sides[2];

	return 0;
}