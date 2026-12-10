/*
1. 아이디어
N의 분해합은 N과 N을 이루는 각 자리수의 합
ex) 256의 분해합 = 245 + 2 + 5 + 6

1) 나누는 수를 10을 나눠가며 + 몫 으로 자릿 수를 찾기
1,000,000 -> 100,000 -> 10,000 -> ...

2) While로 돌면서 몫이 0 인 경우 continue
*/
# include <iostream>
# include <vector>
# include <algorithm>
using namespace std;

int main() {
	int N;
	cin >> N;
	int quo;
	for (int i = 1;i < N;i++) {
		int divisor = 1000000; // 나누는 수
		int num = i; // 자릿수
		int sum = i; // 분해합
		while (divisor != 0) {
			quo = num / divisor; // 자릿수
			num %= divisor;
			divisor /= 10; // 다음 자릿수 찾기
			if (quo == 0) {
				continue;
			}
			sum += quo;
		}
		if (sum == N) {
			cout << i;
			return 0;
		}
	}
	cout << 0;
	return 0;
}