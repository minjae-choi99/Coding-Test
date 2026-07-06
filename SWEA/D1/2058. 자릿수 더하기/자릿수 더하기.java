# include <iostream>
# include <vector>
# include <algorithm>
# include <string>

int main() {
	std::string N;
	std::cin >> N;
	int sum = 0;
	for (int i = 0; i < N.length(); i++) {
		sum += N[i] - '0';
	}

	std::cout << sum;

	return 0;

}