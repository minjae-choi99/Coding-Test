/*
[난이도 하] SW 비전공 필수 > 1대1 가위바위보(D1)
*/

# include <iostream>
# include <vector>
# include <algorithm>

int main() {
	int A, B;
	std::cin >> A >> B;

	// 가위는 1, 바위는 2, 보는 3
	if (A > B) {
		std::cout << "A";
	}
	else {
		std::cout << "B";
	}
	return 0;

}