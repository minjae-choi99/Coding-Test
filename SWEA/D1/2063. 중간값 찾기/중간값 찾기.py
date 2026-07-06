# include <iostream>
# include <vector>
# include <algorithm>

int main() {
	int N;
	std::cin >> N;

	std::vector<int> data(N);
	for (int i = 0; i < N; i++) {
		std::cin >> data[i];
	}
	
	sort(data.begin(), data.end());

	std::cout<<data[N/2];

	return 0;

}